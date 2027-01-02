"""Week 10 registry. Only a trusted provisioning process writes access tables."""
import hmac
import json
import re
import sqlite3
from contextlib import closing
from urllib.parse import urlsplit

from flask import Blueprint, abort, g, jsonify, request
from flask_wtf.csrf import generate_csrf, validate_csrf
from wtforms.validators import ValidationError

SCHEMA = """
CREATE TABLE IF NOT EXISTS members(
    username TEXT PRIMARY KEY NOT NULL, role TEXT NOT NULL
    CHECK(role IN ('submitter','reviewer','viewer','administrator')));
CREATE TABLE IF NOT EXISTS vendors(
    id TEXT PRIMARY KEY NOT NULL, owner TEXT NOT NULL REFERENCES members(username));
CREATE TABLE IF NOT EXISTS records(
    id INTEGER PRIMARY KEY, vendor_id TEXT NOT NULL REFERENCES vendors(id),
    owner TEXT NOT NULL REFERENCES members(username),
    model_id TEXT NOT NULL, version TEXT NOT NULL, label TEXT NOT NULL,
    archived INTEGER NOT NULL DEFAULT 0 CHECK(archived IN (0,1)),
    UNIQUE(vendor_id,model_id,version));
CREATE TABLE IF NOT EXISTS assignments(
    username TEXT NOT NULL REFERENCES members(username),
    record_id INTEGER NOT NULL REFERENCES records(id),
    PRIMARY KEY(username,record_id));
"""
FIELDS = "id,vendor_id,model_id,version,label,archived"
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
VERSION = re.compile(r"[A-Za-z0-9]+(?:[._-][A-Za-z0-9]+)*")


def unique_keys(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Repeated field")
    return dict(pairs)


def payload(*keys):
    try:
        obj = json.loads(request.get_data().decode(), object_pairs_hook=unique_keys)
    except (ValueError, RecursionError):
        abort(400)
    if not isinstance(obj, dict) or set(obj) != set(keys):
        abort(400)
    for key, value in obj.items():
        if not isinstance(value, str) or not value.isprintable() or not value.strip():
            abort(400)
        if key == "label":
            if len(value) > 120:
                abort(400)
            obj[key] = value.strip()
        elif key == "version":
            if len(value) > 32 or not VERSION.fullmatch(value):
                abort(400)
        elif not IDENTIFIER.fullmatch(value):
            abort(400)
    return obj


def install_registry(app, database, origin):
    """Attach after Week 9 login setup. Supply a fixed HTTPS origin without a slash."""
    url = urlsplit(origin)
    if not url.hostname or url.username or origin != "https://" + url.netloc:
        raise ValueError("Expected an HTTPS origin")
    if not app.secret_key or not app.config["SESSION_COOKIE_SECURE"]:
        raise ValueError("Configure a Flask secret and secure session cookie")
    login = app.extensions["merrowgate_require_login"]
    bp = Blueprint("registry", __name__, url_prefix="/registry")

    def connect():
        db = sqlite3.connect(database)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        return db

    with closing(connect()) as db:
        db.executescript(SCHEMA)

    @bp.before_request
    @login
    def authorize():
        if not request.is_secure or request.host_url.rstrip("/") != origin:
            abort(403)
        if not g.get("username") or not g.get("token"):
            abort(401)
        if request.method not in ("GET", "HEAD", "POST"):
            abort(405)
        db = g.registry_db = connect()
        writing = request.method == "POST"
        db.execute("BEGIN IMMEDIATE" if writing else "BEGIN")
        member = db.execute("SELECT role FROM members WHERE username=?", (g.username,)).fetchone()
        if not member or member["role"] not in ("submitter", "reviewer", "viewer"):
            abort(403)
        g.registry_role = member["role"]
        # Sign Flask-WTF tokens with a different key for each verified login.
        secret = app.secret_key
        if isinstance(secret, str):
            secret = secret.encode()
        g.registry_key = hmac.digest(secret, b"registry\0" + g.token, "sha256")
        if writing:
            if (g.registry_role != "submitter" or request.headers.get("Origin") != origin
                    or not request.is_json or request.headers.get("X-Merrowgate") != "1"):
                abort(403)
            try:
                validate_csrf(request.headers.get("X-CSRFToken"),
                              secret_key=g.registry_key, time_limit=900)
            except ValidationError:
                abort(403)

    @bp.teardown_request
    def close_db(error):
        db = g.pop("registry_db", None)
        if db is not None:
            db.close()  # Roll back any uncommitted operation.

    @bp.after_request
    def private(response):
        response.headers["Cache-Control"] = "no-store"
        return response

    def visible(record_id=None, query=""):
        sql = f"SELECT {FIELDS} FROM records WHERE "
        args = [g.username]
        if g.registry_role == "submitter":
            sql += "owner=? AND EXISTS (SELECT 1 FROM vendors v WHERE v.id=records.vendor_id AND v.owner=records.owner)"
        elif g.registry_role in ("reviewer", "viewer"):
            sql += "owner<>? AND id IN (SELECT record_id FROM assignments WHERE username=?)"
            args.append(g.username)
        else:
            abort(403)
        if record_id is not None:
            if record_id > 2**63 - 1:
                abort(404)
            sql += " AND id=?"
            args.append(record_id)
        if query:
            sql += " AND instr(lower(vendor_id||' '||model_id||' '||version||' '||label),lower(?))>0"
            args.append(query)
        return [dict(row) for row in g.registry_db.execute(sql + " ORDER BY id", args)]

    def one(record_id):
        rows = visible(record_id)
        if not rows:
            abort(404)
        return rows[0]

    @bp.get("/csrf")
    def csrf():
        return jsonify(token=generate_csrf(secret_key=g.registry_key))

    @bp.get("")
    def listing():
        query = request.args.get("q", "")
        if (set(request.args) - {"q"} or len(request.args.getlist("q")) > 1
                or len(query) > 100 or (query and not query.isprintable())):
            abort(400)
        rows = visible(query=query)
        return jsonify(records=rows, total=len(rows), active=sum(not r["archived"] for r in rows))

    @bp.get("/<int:rid>")
    def detail(rid):
        return jsonify(one(rid))

    @bp.get("/<int:rid>/export")
    def export(rid):
        if g.registry_role not in ("submitter", "reviewer"):
            abort(404)
        return jsonify(one(rid)), {"Content-Disposition": "attachment; filename=record.json"}

    @bp.post("")
    def create():
        data = payload("vendor_id", "model_id", "version", "label")
        db = g.registry_db
        if not db.execute("SELECT 1 FROM vendors WHERE id=? AND owner=?",
                          (data["vendor_id"], g.username)).fetchone():
            abort(404)
        cursor = db.execute("""
            INSERT INTO records(vendor_id, model_id, version, label, owner)
            VALUES (:vendor_id, :model_id, :version, :label, :owner)
            ON CONFLICT(vendor_id,model_id,version) DO NOTHING
        """, dict(data, owner=g.username))
        if not cursor.rowcount:
            abort(409)
        result = one(cursor.lastrowid)
        db.commit()
        return jsonify(result), 201

    @bp.post("/<int:rid>/edit")
    def edit(rid):
        if one(rid)["archived"]:
            abort(409)
        label = payload("label")["label"]
        g.registry_db.execute("UPDATE records SET label=? WHERE id=?", (label, rid))
        g.registry_db.commit()
        return jsonify(label=label)

    @bp.post("/<int:rid>/archive")
    def archive(rid):
        if one(rid)["archived"]:
            abort(409)
        payload()
        g.registry_db.execute("UPDATE records SET archived=1 WHERE id=?", (rid,))
        g.registry_db.commit()
        return jsonify(archived=True)

    app.register_blueprint(bp)
