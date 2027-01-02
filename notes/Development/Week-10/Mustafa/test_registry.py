"""Exercise real Flask requests and SQLite with a synthetic Week 9 login."""
import secrets
import sqlite3

import pytest
from flask import Flask, g

from registry import install_registry

SITE = "https://localhost"
DATA = dict(vendor_id="north", model_id="fraud", version="v1", label="Cards")


@pytest.fixture
def api(tmp_path):
    app = Flask(__name__)
    app.config.update(TESTING=True, SECRET_KEY=secrets.token_bytes(32),
                      SESSION_COOKIE_SECURE=True)
    path = tmp_path / "test.db"
    who = ["alice", secrets.token_bytes(32)]

    def login(view):
        def guard():
            if not who[0]:
                return "", 401
            g.username, g.token = who
            return view()
        return guard

    app.extensions["merrowgate_require_login"] = login
    install_registry(app, path, SITE)
    db = sqlite3.connect(path)
    db.executescript("""
        INSERT INTO members VALUES ('alice','submitter'),('bob','submitter'),
          ('r','reviewer'),('v','viewer'),('admin','administrator');
        INSERT INTO vendors VALUES ('north','alice'),('south','bob');
    """)
    client = app.test_client()

    def call(url="", data=None, *, token=None, origin=SITE, raw=None):
        headers = {"Origin": origin, "X-Merrowgate": "1"}
        if data is not None or raw is not None:
            if token is None:
                token = call("/csrf").json["token"]
            if token:
                headers["X-CSRFToken"] = token
            return client.post("/registry" + url, base_url=SITE, headers=headers,
                               json=data, data=raw, content_type="application/json")
        return client.get("/registry" + url, base_url=SITE)

    assert call("", DATA).status_code == 201
    who[0] = "bob"
    assert call("", dict(DATA, vendor_id="south")).status_code == 201
    db.executescript("INSERT INTO assignments VALUES ('r',1),('v',1),('admin',1),('bob',1);")
    who[0] = "alice"
    yield call, who, db
    db.close()


@pytest.mark.parametrize("user,ids,exports", [
    ("alice", [1], True), ("bob", [2], True), ("r", [1], True), ("v", [1], False)
])
def test_scope(api, user, ids, exports):
    call, who, _ = api
    who[0] = user
    for query in ("", "?q=fraud"):
        result = call(query).json
        assert result["total"] == 1
        assert [item["id"] for item in result["records"]] == ids
    for i in (1, 2):
        assert call(f"/{i}").status_code == (200 if i in ids else 404)
        assert call(f"/{i}/export").status_code == (200 if i in ids and exports else 404)
        if user in ("r", "v") or i not in ids:
            assert call(f"/{i}/edit", {"label": "Changed"}).status_code in (403, 404)
            assert call(f"/{i}/archive", {}).status_code in (403, 404)
    if user in ("r", "v"):
        assert call("", dict(DATA, version="v2")).status_code == 403


@pytest.mark.parametrize("user,status", [(None,401), ("unknown",403), ("admin",403)])
def test_closed(api, user, status):
    call, who, _ = api
    token = call("/csrf").json["token"]
    who[0] = user
    for url in ("", "/csrf", "/1", "/1/export"):
        assert call(url).status_code == status
    for url in ("", "/1/edit", "/1/archive"):
        assert call(url, {}, token=token).status_code == status


def test_assignment_changes(api):
    call, who, db = api
    who[0] = "r"
    db.executescript("DELETE FROM assignments WHERE username='r';")
    assert call().json["total"] == 0
    assert call("/1/export").status_code == 404
    db.executescript("""UPDATE members SET role='reviewer' WHERE username='alice';
                       INSERT INTO assignments VALUES ('alice',1);""")
    who[0] = "alice"
    assert call("/1").status_code == 404


@pytest.mark.parametrize("bad", [
    {"owner":"bob"}, {"role":"administrator"}, {"vendor_id":"../"}, {"model_id":None},
    {"model_id":"x"*65}, {"model_id":"bad id"}, {"version":1}, {"version":"v1\n"},
    {"version":".."}, {"label":""}, {"label":"  "}, {"label":"a\x00b"}, {"label":"x"*121}
])
def test_invalid(api, bad):
    call, _, _ = api
    assert call("", dict(DATA, version="v2") | bad).status_code == 400
    assert call().json["total"] == 1


def test_ownership(api):
    call, _, _ = api
    assert call("", dict(DATA, vendor_id="south", version="v2")).status_code == 404
    assert call("", DATA).status_code == 409
    assert call("/1/edit", {"owner":"bob"}).status_code == 400
    assert call("/1/archive", {"id":2}).status_code == 400
    assert call("/1/edit", raw='{"label":"x","label":"y"}').status_code == 400


def test_csrf(api):
    call, who, db = api
    for url, body in [("", dict(DATA, version="v2")), ("/1/edit", {"label":"New"}),
                      ("/1/archive", {})]:
        for token in ("", "bad"):
            assert call(url, body, token=token).status_code == 403
        assert call(url, body, origin="https://other.invalid").status_code == 403
    old = call("/csrf").json["token"]
    who[1] = secrets.token_bytes(32)
    assert call("/1/archive", {}, token=old).status_code == 403
    assert db.execute("SELECT label, archived FROM records WHERE owner='alice'").fetchall() == [("Cards",0)]


def test_expired_token(api, monkeypatch):
    from itsdangerous import TimestampSigner

    call, _, _ = api
    monkeypatch.setattr(TimestampSigner, "get_timestamp", lambda self: 1000)
    token = call("/csrf").json["token"]
    monkeypatch.setattr(TimestampSigner, "get_timestamp", lambda self: 1901)
    assert call("/1/archive", {}, token=token).status_code == 403
    assert call("/1").json["archived"] == 0


def test_search_and_export(api):
    call, _, _ = api
    assert call("?q=south").json["total"] == 0
    assert call("?q=a&q=b").status_code == 400
    assert call("?owner=bob").status_code == 400
    response = call("/1/export")
    assert response.json == dict(DATA, id=1, archived=0)
    assert response.headers["Cache-Control"] == "no-store"
    assert call("/1/archive").status_code == 405


def test_history(api):
    call, _, db = api
    db.executescript("""CREATE TABLE reviews(record INTEGER REFERENCES records(id));
                        INSERT INTO reviews VALUES (1);""")
    assert call("", dict(DATA, version="v2")).status_code == 201
    assert call("/1/edit", {"label":"Card payments"}).json["label"] == "Card payments"
    assert call("/1/archive", {}).status_code == 200
    assert call("/1/edit", {"label":"Rewritten"}).status_code == 409
    assert call().json["active"] == 1
    assert call().json["total"] == 2
    assert db.execute("SELECT version, archived FROM reviews JOIN records ON record=id").fetchone() == ("v1",1)
