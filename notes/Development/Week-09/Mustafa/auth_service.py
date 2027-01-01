"""Week 9 authentication API for the local synthetic demo. No legacy history routes."""
import base64
import hmac
import os
import re
import secrets
import sqlite3
import time
from contextlib import contextmanager
from functools import wraps
from pathlib import Path

import pyotp
from hashlib import sha256
import segno
from argon2 import PasswordHasher, Type
from argon2.exceptions import VerificationError
from cryptography.fernet import Fernet, InvalidToken
from flask import Flask, g, jsonify, request

CHALLENGE = 300
IDLE = 900
LIFETIME = 8 * 3600
WINDOW = 300
ATTEMPTS = 5
COOKIE = "__Host-merrowgate"
HASHER = PasswordHasher(type=Type.ID, time_cost=2, memory_cost=19456, parallelism=1)
SCHEMA = """
CREATE TABLE IF NOT EXISTS config (id INTEGER PRIMARY KEY, marker BLOB NOT NULL);
CREATE TABLE IF NOT EXISTS users (
 name TEXT PRIMARY KEY, password_hash TEXT NOT NULL, seed BLOB NOT NULL, last_step INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS workspaces (
 name TEXT PRIMARY KEY REFERENCES users(name), identifier TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS recovery (
 name TEXT NOT NULL REFERENCES users(name), slot INTEGER NOT NULL, digest TEXT NOT NULL,
 PRIMARY KEY(name, slot));
CREATE TABLE IF NOT EXISTS tickets (
 digest BLOB PRIMARY KEY, name TEXT NOT NULL, phase TEXT NOT NULL,
 expires INTEGER NOT NULL, last_seen INTEGER NOT NULL, password_hash TEXT, seed BLOB);
CREATE TABLE IF NOT EXISTS limits (
 bucket BLOB PRIMARY KEY, attempts INTEGER NOT NULL, expires INTEGER NOT NULL);
"""


def load_key(name):
    try:
        raw = base64.b64decode(os.environ[name], altchars=b"-_", validate=True)
        if len(raw) != 32:
            raise ValueError()
        return raw
    except (KeyError, ValueError):
        raise RuntimeError(f"{name} requires a base64-encoded 32-byte random key") from None


def valid_hash(digest, value):
    try:
        return HASHER.verify(digest, value)
    except VerificationError:
        return False


def create_app(database=None, *, clock=time.time, dashboard=None, invite_hash=None):
    session_key = load_key("MERROWGATE_SESSION_KEY")
    seed_key = load_key("MERROWGATE_SEED_KEY")
    if hmac.compare_digest(session_key, seed_key):
        raise RuntimeError("Independent server keys are required")
    box = Fernet(base64.urlsafe_b64encode(seed_key))
    path = Path(database or Path.home() / ".merrowgate" / "accounts.sqlite3")
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if dashboard is not None and not re.fullmatch(r"[0-9a-f]{64}", invite_hash or ""):
        raise RuntimeError("MERROWGATE_INVITE_HASH requires a SHA-256 digest")
    app = dashboard or Flask(__name__, static_folder=None)
    app.config.update(MAX_CONTENT_LENGTH=8192, TRUSTED_HOSTS=["localhost", "127.0.0.1"])
    dummy = HASHER.hash(secrets.token_urlsafe(32))

    @contextmanager
    def transaction():
        # Serialize check-and-consume across local workers, including recovery and TOTP.
        db = sqlite3.connect(path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            with db:
                db.execute("PRAGMA foreign_keys=ON")
                db.execute("BEGIN IMMEDIATE")
                yield db
        finally:
            db.close()

    with transaction() as db:
        db.executescript(SCHEMA)
        marker = b"merrowgate:accounts:v1"
        db.execute("INSERT OR IGNORE INTO config VALUES (1,?)", (box.encrypt(marker),))
        try:
            if box.decrypt(db.execute("SELECT marker FROM config WHERE id=1").fetchone()[0]) != marker:
                raise InvalidToken
        except InvalidToken:
            raise RuntimeError("The account encryption key does not match this store") from None

    def digest(value):
        return hmac.digest(session_key, value.encode(), "sha256")

    def throttle(db, bucket, maximum):
        key = digest("limit:" + bucket)
        db.execute("DELETE FROM limits WHERE expires<=?", (g.now,))
        db.execute("INSERT INTO limits VALUES (?,1,?) ON CONFLICT(bucket) "
                   "DO UPDATE SET attempts=attempts+1", (key, g.now + WINDOW))
        row = db.execute("SELECT * FROM limits WHERE bucket=?", (key,)).fetchone()
        if row["attempts"] > maximum:
            return jsonify(error="Try again later."), 429, {"Retry-After": str(row["expires"] - g.now)}
        return None

    def ticket(db, phase):
        row = db.execute("SELECT * FROM tickets WHERE digest=? AND phase=? AND expires>?",
                         (g.token, phase, g.now)).fetchone()
        if row and phase == "full" and row["last_seen"] + IDLE <= g.now:
            return None
        return row

    def rotate(db, name, phase, payload, password_hash=None, seed=None):
        db.execute("DELETE FROM tickets WHERE digest=? OR expires<=?", (g.token, g.now))
        value = secrets.token_urlsafe(32)
        duration = LIFETIME if phase == "full" else CHALLENGE
        db.execute("INSERT INTO tickets VALUES (?,?,?,?,?,?,?)",
                   (digest("ticket:" + value), name, phase, g.now + duration,
                    g.now, password_hash, seed))
        response = jsonify(payload)
        response.set_cookie(COOKIE, value, secure=True, httponly=True, samesite="Strict",
                            path="/", max_age=duration)
        return response

    def check_totp(encrypted, name, code, previous):
        if not re.fullmatch(r"[0-9]{6}", code):
            return None
        owner, seed = box.decrypt(encrypted).decode().split(":", 1)
        if owner != name:
            raise InvalidToken
        totp = pyotp.TOTP(seed)
        current = g.now // totp.interval
        # Prefer the newest step, including in the unlikely event of a code collision.
        for step in (current + 1, current, current - 1):
            if step > previous and hmac.compare_digest(code, totp.generate_otp(step)):
                return step
        return None

    def deny():
        return jsonify(error="Sign-in could not be verified."), 401

    @app.before_request
    def protect():
        if not request.is_secure:
            return jsonify(error="HTTPS required."), 403
        if request.method == "POST":
            # Same-origin JSON only. Never enable cross-origin access to these routes.
            if (request.headers.get("Origin") != request.host_url.rstrip("/")
                    or not request.is_json or request.headers.get("X-Merrowgate") != "1"):
                return jsonify(error="Invalid request."), 403
            g.data = request.get_json(silent=True)
            if not isinstance(g.data, dict):
                return jsonify(error="Expected a JSON object."), 400
        g.now = int(clock())
        g.token = digest("ticket:" + request.cookies.get(COOKIE, ""))

    @app.after_request
    def private(response):
        response.headers.update({"Cache-Control": "no-store", "Referrer-Policy": "no-referrer",
                                 "X-Content-Type-Options": "nosniff",
                                 "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'"})
        return response

    @app.errorhandler(InvalidToken)
    @app.errorhandler(sqlite3.Error)
    def unavailable(error):
        return jsonify(error="Authentication unavailable."), 503

    @app.post("/auth/enroll")
    @app.post("/auth/login")
    def start():
        name, password = g.data.get("username"), g.data.get("password")
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{3,64}", name):
            return jsonify(error="Use a 3–64 character account name."), 400
        name = name.lower()
        if (not isinstance(password, str) or not 15 <= len(password) <= 256
                or re.search(r"[\ud800-\udfff]", password)):
            return jsonify(error="Use a password of 15–256 characters."), 400
        enrolling = request.path == "/auth/enroll"
        with transaction() as db:
            limited = (throttle(db, "ip:" + (request.remote_addr or "unknown"), 40)
                       or throttle(db, request.path + ":" + name, ATTEMPTS))
            if limited:
                return limited
            user = db.execute("SELECT * FROM users WHERE name=?", (name,)).fetchone()
            if enrolling:
                if dashboard is not None:
                    supplied = g.data.get("invite")
                    if (not invite_hash or not isinstance(supplied, str)
                            or not hmac.compare_digest(sha256(supplied.encode("utf8","replace")).hexdigest(), invite_hash)
                            or db.execute("SELECT 1 FROM users").fetchone()):
                        return deny()
                if user:
                    return jsonify(error="Account unavailable."), 409
                seed = pyotp.random_base32()
                uri = pyotp.TOTP(seed).provisioning_uri(name=name, issuer_name="Merrowgate")
                payload = {"provisioning_uri": uri}
                if dashboard is not None:
                    payload["qr"] = segno.make_qr(uri).png_data_uri(scale=5)
                return rotate(db, name, "enroll", payload,
                              HASHER.hash(password), box.encrypt(f"{name}:{seed}".encode()))
            if not valid_hash(user["password_hash"] if user else dummy, password) or not user:
                return deny()
            return rotate(db, name, "challenge", {"next": "second_factor"})

    def issue_codes(db, name):
        codes = [f"{i}-{secrets.token_hex(16)}" for i in range(8)]
        db.executemany("INSERT INTO recovery VALUES (?,?,?)",
                       [(name, i, HASHER.hash(value)) for i, value in enumerate(codes)])
        return codes

    @app.get("/auth/security")
    def security_status():
        with transaction() as db:
            active = ticket(db, "full")
            if not active:
                return deny()
            name = active["name"]
            remaining = db.execute("SELECT COUNT(*) FROM recovery WHERE name=?", (name,)).fetchone()[0]
            sessions = db.execute("SELECT COUNT(*) FROM tickets WHERE name=? AND phase='full' "
                                  "AND expires>? AND last_seen>?", (name, g.now, g.now-IDLE)).fetchone()[0]
            return jsonify(remaining=remaining, sessions=sessions)

    @app.post("/auth/recovery/replace")
    def replace_recovery():
        with transaction() as db:
            active = ticket(db, "full")
            if not active:
                return deny()
            if g.data.get("confirm") is not True:
                return jsonify(error="Confirm replacement first."), 400
            name = active["name"]
            limited = throttle(db, "replace:" + name, ATTEMPTS)
            if limited:
                return limited
            user = db.execute("SELECT * FROM users WHERE name=?", (name,)).fetchone()
            password, code = g.data.get("password"), g.data.get("code")
            step = None
            if (user and isinstance(password, str) and 15 <= len(password) <= 256
                    and not re.search(r"[\ud800-\udfff]", password) and isinstance(code, str)
                    and valid_hash(user["password_hash"], password)):
                step = check_totp(user["seed"], name, code, user["last_step"])
            if step is None:
                return jsonify(error="Check your password and use a fresh authenticator code."), 403
            # One transaction covers every change, including TOTP consumption and session rotation.
            db.execute("UPDATE users SET last_step=? WHERE name=?", (step, name))
            db.execute("DELETE FROM recovery WHERE name=?", (name,))
            codes = issue_codes(db, name)
            revoke_all(db, name)
            return rotate(db, name, "full", {"recovery_codes": codes})

    @app.post("/auth/confirm")
    def confirm():
        with transaction() as db:
            pending = ticket(db, "enroll")
            if not pending:
                return deny()
            name = pending["name"]
            limited = throttle(db, "confirm:" + name, ATTEMPTS)
            if limited:
                return limited
            code = g.data.get("code")
            if not isinstance(code, str):
                return deny()
            step = check_totp(pending["seed"], name, code, -1)
            if step is None:
                return deny()
            if dashboard is not None and db.execute("SELECT 1 FROM users").fetchone():
                return deny()
            created = db.execute("INSERT OR IGNORE INTO users VALUES (?,?,?,?)",
                                 (name, pending["password_hash"], pending["seed"], step))
            if not created.rowcount:
                return deny()
            codes = issue_codes(db, name)
            db.execute("DELETE FROM tickets WHERE name=? AND phase='enroll'", (name,))
            return rotate(db, name, "full", {"recovery_codes": codes})

    def revoke_all(db, name):
        db.execute("DELETE FROM tickets WHERE name=?", (name,))

    @app.post("/auth/verify")
    def verify():
        with transaction() as db:
            pending = ticket(db, "challenge")
            if not pending:
                return deny()
            name = pending["name"]
            limited = throttle(db, "factor:" + name, ATTEMPTS)
            if limited:
                return limited
            code = g.data.get("code")
            if not isinstance(code, str):
                return deny()
            if re.fullmatch(r"[0-7]-[0-9a-f]{32}", code):
                row = db.execute("SELECT digest FROM recovery WHERE name=? AND slot=?",
                                 (name, int(code[0]))).fetchone()
                if not row or not valid_hash(row["digest"], code):
                    return deny()
                db.execute("DELETE FROM recovery WHERE name=? AND slot=?", (name, int(code[0])))
                # Cancel older sessions and password challenges before issuing a fresh ticket.
                revoke_all(db, name)
            else:
                user = db.execute("SELECT * FROM users WHERE name=?", (name,)).fetchone()
                step = check_totp(user["seed"], name, code, user["last_step"])
                if step is None:
                    return deny()
                db.execute("UPDATE users SET last_step=? WHERE name=?", (step, name))
            return rotate(db, name, "full", {"authenticated": True})

    def authenticate():
        with transaction() as db:
            active = ticket(db, "full")
            if not active:
                return False
            db.execute("UPDATE tickets SET last_seen=? WHERE digest=?", (g.now, g.token))
            g.username = active["name"]
            # A newly created store must never inherit files by matching a username.
            db.execute("INSERT OR IGNORE INTO workspaces VALUES (?,?)",
                       (g.username, secrets.token_hex(16)))
            g.workspace = db.execute("SELECT identifier FROM workspaces WHERE name=?",
                                     (g.username,)).fetchone()[0]
            return True

    def require_login(view):
        @wraps(view)
        def protected(*args, **kwargs):
            if not authenticate():
                return deny()
            return view(*args, **kwargs)
        return protected

    app.extensions["merrowgate_require_login"] = require_login
    app.extensions["merrowgate_authenticate"] = authenticate

    @app.get("/auth/profile")
    @require_login
    def profile():
        return jsonify(username=g.username)

    @app.post("/auth/logout", defaults={"everywhere": False})
    @app.post("/auth/logout-all", defaults={"everywhere": True})
    def logout(everywhere):
        with transaction() as db:
            if everywhere:
                active = ticket(db, "full")
                if not active:
                    return deny()
                revoke_all(db, active["name"])
            else:
                db.execute("DELETE FROM tickets WHERE digest=?", (g.token,))
        response = jsonify(authenticated=False)
        response.delete_cookie(COOKIE, path="/", secure=True, httponly=True, samesite="Strict")
        return response

    return app
