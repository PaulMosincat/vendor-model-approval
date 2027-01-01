"""Disposable accounts and keys only. No personal review history is opened."""
import secrets
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace

import pyotp
import pytest
from cryptography.fernet import Fernet
from werkzeug.serving import make_server

import auth_service as auth

URL = "https://localhost"
HEADERS = {"Origin": URL, "X-Merrowgate": "1"}


def send(client, route, **data):
    return client.post("/auth/" + route, base_url=URL, headers=HEADERS, json=data)


def profile(client):
    return client.get("/auth/profile", base_url=URL)


@pytest.fixture
def env(tmp_path, monkeypatch):
    for key in ("MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY"):
        monkeypatch.setenv(key, Fernet.generate_key().decode())
    e = SimpleNamespace(now=1800000000, path=tmp_path / "test.sqlite3",
                        credentials=dict(username="demo-user", password=secrets.token_urlsafe(24)))
    e.create = lambda: auth.create_app(e.path, clock=lambda: e.now)
    e.app = e.create()
    e.client = e.app.test_client()
    return e


@pytest.fixture
def enrolled(env):
    c = env.client
    setup = send(c, "enroll", **env.credentials)
    env.totp = pyotp.parse_uri(setup.json["provisioning_uri"])
    env.codes = send(c, "confirm", code=env.totp.at(env.now)).json["recovery_codes"]
    assert len(set(env.codes)) == 8
    assert profile(c).status_code == 200
    send(c, "logout")
    env.now += 30
    return env


@pytest.mark.parametrize("action", ["recover", "logout-all"])
def test_account_wide_signout(enrolled, action):
    e = enrolled
    other = e.app.test_client()
    setup = send(other, "enroll", username="other-user", password=secrets.token_urlsafe(24))
    otp = pyotp.parse_uri(setup.json["provisioning_uri"])
    assert send(other, "confirm", code=otp.at(e.now)).status_code == 200

    old, pending, current = e.client, e.app.test_client(), e.create().test_client()
    for client in (old, pending, current):
        assert send(client, "login", **e.credentials).status_code == 200
    assert send(old, "verify", code=e.totp.at(e.now)).status_code == 200
    e.now += 30
    if action == "recover":
        assert send(current, "verify", code="invalid").status_code == 401
        assert profile(old).status_code == 200
        assert send(current, "verify", code=e.codes[0]).status_code == 200
        assert profile(current).status_code == 200
    else:
        assert send(pending, "logout-all").status_code == 401
        assert profile(old).status_code == 200
        assert send(current, "verify", code=e.totp.at(e.now)).status_code == 200
        assert profile(old).status_code == 200
        assert send(current, "logout-all", username="other-user").status_code == 200
        assert profile(current).status_code == 401
    assert profile(old).status_code == 401
    assert send(pending, "verify", code=e.codes[1]).status_code == 401
    assert profile(other).status_code == 200


def test_requires_distinct_valid_keys(env, monkeypatch):
    for key in ("MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY"):
        with monkeypatch.context() as change:
            change.delenv(key)
            with pytest.raises(RuntimeError):
                env.create()
            change.setenv(key, "invalid")
            with pytest.raises(RuntimeError):
                env.create()
    key = Fernet.generate_key().decode()
    monkeypatch.setenv("MERROWGATE_SEED_KEY", key)
    with pytest.raises(RuntimeError, match="does not match"):
        env.create()
    monkeypatch.setenv("MERROWGATE_SESSION_KEY", key)
    with pytest.raises(RuntimeError, match="Independent"):
        env.create()


def test_enrollment_requires_confirmation(env):
    c = env.client
    uri = send(c, "enroll", **env.credentials).json["provisioning_uri"]
    assert profile(c).status_code == 401
    assert send(c, "login", **env.credentials).status_code == 401
    assert send(c, "confirm", code="invalid").status_code == 401
    totp = pyotp.parse_uri(uri)
    assert send(c, "confirm", code=totp.at(env.now)).status_code == 200
    assert send(c, "confirm", code=totp.at(env.now)).status_code == 401
    assert send(c, "enroll", **env.credentials).status_code == 409
    send(c, "login", **env.credentials)
    assert send(c, "verify", code=totp.at(env.now)).status_code == 401


def test_password_only_invalid_codes_and_replay(enrolled):
    e = enrolled
    c = e.client
    assert send(c, "login", username="demo-user", password=secrets.token_hex(20)).status_code == 401
    assert send(c, "login", **e.credentials).json == {"next": "second_factor"}
    assert profile(c).status_code == 401
    bad = next(f"{i:06}" for i in range(10) if not e.totp.verify(
        f"{i:06}", for_time=e.now, valid_window=1))
    assert send(c, "verify", code=bad).status_code == 401
    assert profile(c).status_code == 401
    code = e.totp.at(e.now)
    assert send(c, "verify", code=code).status_code == 200
    other = e.create().test_client()
    send(other, "login", **e.credentials)
    assert send(other, "verify", code=code).status_code == 401
    assert profile(other).status_code == 401


def test_recovery_one_use_even_concurrently(enrolled):
    e = enrolled
    clients = [e.app.test_client(), e.app.test_client()]
    assert send(clients[0], "verify", code=e.codes[0]).status_code == 401
    for c in clients:
        send(c, "login", **e.credentials)
    with ThreadPoolExecutor(max_workers=2) as pool:
        statuses = list(pool.map(lambda c: send(c, "verify", code=e.codes[0]).status_code, clients))
    assert sorted(statuses) == [200, 401]
    c = e.create().test_client()
    send(c, "login", **e.credentials)
    assert send(c, "verify", code=e.codes[0]).status_code == 401
    assert send(c, "verify", code=e.codes[1]).status_code == 200


def test_hashes_and_secret_storage(enrolled):
    e = enrolled
    with sqlite3.connect(e.path) as db:
        digest, seed = db.execute("SELECT password_hash,seed FROM users").fetchone()
        assert digest.startswith("$argon2id$") and auth.HASHER.verify(digest, e.credentials["password"])
        assert e.totp.secret.encode() not in seed
        assert not db.execute("SELECT count(*) FROM tickets").fetchone()[0]
        for slot, value in db.execute("SELECT slot,digest FROM recovery"):
            assert value.startswith("$argon2id$") and auth.HASHER.verify(value, e.codes[slot])
    assert all(s.encode() not in e.path.read_bytes()
               for s in [e.totp.secret, e.credentials["password"], *e.codes])


def test_throttle_survives_restart_and_expires(enrolled):
    e = enrolled
    for _ in range(auth.ATTEMPTS):
        assert send(e.client, "login", username="DEMO-USER", password=secrets.token_hex(20)).status_code == 401
    c = e.create().test_client()
    throttled = send(c, "login", **e.credentials)
    assert throttled.status_code == 429 and int(throttled.headers["Retry-After"]) > 0
    e.now += auth.WINDOW
    assert send(c, "login", **e.credentials).status_code == 200
    for _ in range(auth.ATTEMPTS):
        assert send(c, "verify", code="invalid").status_code == 401
    send(c, "login", **e.credentials)
    assert send(c, "verify", code=e.codes[0]).status_code == 429


def test_session_rotation_cookie_flags_and_revocation(enrolled):
    c = enrolled.client
    send(c, "login", **enrolled.credentials)
    partial = c.get_cookie(auth.COOKIE).value
    response = send(c, "verify", code=enrolled.codes[0])
    cookie = c.get_cookie(auth.COOKIE)
    assert cookie.value != partial and cookie.secure and cookie.http_only
    assert cookie.same_site == "Strict" and cookie.path == "/"
    assert response.cache_control.no_store
    copy = enrolled.app.test_client()
    copy.set_cookie(auth.COOKIE, partial)
    assert profile(copy).status_code == 401
    copy.set_cookie(auth.COOKIE, cookie.value)
    assert profile(copy).status_code == 200
    assert send(c, "logout").status_code == 200
    assert profile(copy).status_code == profile(c).status_code == 401


def test_session_deadlines(enrolled):
    e = enrolled
    c = e.client
    send(c, "login", **e.credentials)
    e.now += auth.CHALLENGE
    assert send(c, "verify", code=e.codes[0]).status_code == 401
    send(c, "login", **e.credentials)
    send(c, "verify", code=e.codes[0])
    e.now += auth.IDLE
    assert profile(c).status_code == 401
    send(c, "login", **e.credentials)
    send(c, "verify", code=e.codes[1])
    for _ in range(auth.LIFETIME // 600 - 1):
        e.now += 600
        assert profile(c).status_code == 200
    e.now += 600
    assert profile(c).status_code == 401


def test_transport_origin_and_loopback(env):
    client = env.client
    assert client.get("/auth/profile").status_code == 403
    for headers in ({}, {"Origin": URL}, {**HEADERS, "Origin": "https://example.org"}):
        assert client.post("/auth/login", base_url=URL, headers=headers, json={}).status_code == 403
    assert client.get("/history", base_url=URL).status_code == 404
    server = make_server("127.0.0.1", 0, env.app)
    try:
        assert server.server_address[0] == "127.0.0.1"
    finally:
        server.server_close()


def test_pending_enrollment_expires_and_does_not_claim_account(env):
    c = env.client
    uri = send(c, "enroll", **env.credentials).json["provisioning_uri"]
    env.now += auth.CHALLENGE
    assert send(c, "confirm", code=pyotp.parse_uri(uri).at(env.now)).status_code == 401
    assert send(c, "login", **env.credentials).status_code == 401
    assert send(c, "enroll", **env.credentials).status_code == 200


def test_guard_for_partner_routes(enrolled):
    e = enrolled
    app = e.create()

    @app.get("/private")
    @app.extensions["merrowgate_require_login"]
    def example():
        return {"owner": auth.g.username}

    c = app.test_client()
    send(c, "login", **e.credentials)
    assert c.get("/private", base_url=URL).status_code == 401
    send(c, "verify", code=e.codes[0])
    assert c.get("/private", base_url=URL).json == {"owner": "demo-user"}
    send(c, "logout")
    assert c.get("/private", base_url=URL).status_code == 401


def test_address_cap_across_names(env):
    c = env.client
    for i in range(40):
        assert send(c, "login", username=f"user{i}", password=secrets.token_hex(20)).status_code == 401
    assert send(c, "enroll", **env.credentials).status_code == 429


def signed(e):
    c=e.client
    send(c,"login",**e.credentials)
    assert send(c,"verify",code=e.totp.at(e.now)).status_code==200
    return c

def replace(e, c, **kwargs):
    data=dict(password=e.credentials["password"], code=e.totp.at(e.now), confirm=True)
    data.update(kwargs)
    return send(c,"recovery/replace",**data)

def test_replace_requires_fresh_evidence(enrolled):
    e=enrolled
    assert replace(e,e.client).status_code==401
    c=signed(e)
    assert replace(e,c).status_code==403
    e.now+=30
    assert replace(e,c,confirm=False).status_code==400
    assert replace(e,c,password="incorrect").status_code==403
    assert replace(e,c,code=e.codes[0]).status_code==403
    assert c.post('/auth/recovery/replace',base_url=URL,json={}).status_code==403
    with sqlite3.connect(e.path) as db:
        assert auth.valid_hash(db.execute('SELECT digest FROM recovery WHERE slot=0').fetchone()[0],e.codes[0])
    e.now+=auth.IDLE
    assert replace(e,c).status_code==401

def test_replace_revoke_replay_restart(enrolled):
    e=enrolled
    c=signed(e)
    old=e.create().test_client()
    pending=e.app.test_client()
    e.now+=30
    for x in (old,pending):
        send(x,"login",**e.credentials)
    assert send(old,"verify",code=e.totp.at(e.now)).status_code==200
    e.now+=30
    result=replace(e,c)
    assert result.status_code==200 and result.headers["Cache-Control"]=="no-store"
    codes=result.json["recovery_codes"]
    assert len(set(codes))==8 and not set(codes).intersection(e.codes)
    assert profile(c).status_code==200 and profile(old).status_code==401
    assert send(pending,"verify",code=codes[0]).status_code==401
    assert replace(e,c).status_code==403
    with sqlite3.connect(e.path) as db:
        rows=db.execute("SELECT slot,digest FROM recovery").fetchall()
        assert len(rows)==8
        for i,h in rows:
            assert h.startswith("$argon2id$") and auth.valid_hash(h,codes[i])
    e.now+=301
    x=e.create().test_client()
    send(x,"login",**e.credentials)
    assert send(x,"verify",code=e.codes[0]).status_code==401
    assert send(x,"verify",code=codes[0]).status_code==200
    assert x.get('/auth/security',base_url=URL).json["remaining"]==7
    send(x,"login",**e.credentials)
    assert send(x,"verify",code=codes[0]).status_code==401

def test_replace_throttles(enrolled):
    e=enrolled
    c=signed(e)
    e.now+=30
    for _ in range(auth.ATTEMPTS):
        assert replace(e,c,code="bad").status_code==403
    assert replace(e,c).status_code==429

def test_replace_failure_rolls_back(enrolled):
    e=enrolled
    c=signed(e)
    e.now+=30
    with sqlite3.connect(e.path) as db:
        db.execute("CREATE TRIGGER fail BEFORE INSERT ON recovery BEGIN SELECT RAISE(ABORT,'test'); END")
    assert replace(e,c).status_code==503
    assert profile(c).status_code==200
    with sqlite3.connect(e.path) as db:
        assert db.execute("SELECT count(*) FROM recovery").fetchone()[0]==8
        db.execute("DROP TRIGGER fail")
    assert replace(e,c).status_code==200
