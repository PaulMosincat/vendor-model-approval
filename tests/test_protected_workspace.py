import hashlib
import runpy
import secrets
import sqlite3
import time

import pyotp
from cryptography.fernet import Fernet
from unittest.mock import patch
from pathlib import Path


url = "https://127.0.0.1:8000"


def post(c, path, **data):
    return c.post(
        "/auth/" + path,
        base_url=url,
        headers={"Origin": url, "X-Merrowgate": "1"},
        json=data,
    )


def get(c, path):
    return c.get(path, base_url=url)


def blocked(c, slug):
    for path in [
        "/",
        "/reviews",
        "/history",
        "/about",
        "/founders",
        "/account",
        "/security",
        "/history/fake",
    ]:
        assert get(c, path).status_code == 303, path
    assert get(c, "/auth/security").status_code == 401
    assert get(c, "/static/security.js").status_code == 401
    assert post(c, "recovery/replace", confirm=True).status_code == 401
    assert get(c, "/history/fake/receipt").status_code == 401
    assert (
        c.post(
            "/preview/" + slug, base_url=url, headers={"Origin": url, "X-Merrowgate": "1"}, json={}
        ).status_code
        == 401
    )


@patch("time.time", return_value=1800000000)
def test_access(clock, tmp_path, monkeypatch):
    invite = secrets.token_hex(16)
    for key in ("MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY"):
        monkeypatch.setenv(key, Fernet.generate_key().decode())
    monkeypatch.setenv("MERROWGATE_INVITE_HASH", hashlib.sha256(invite.encode()).hexdigest())
    monkeypatch.setenv("MERROWGATE_AUTH", "1")
    monkeypatch.setenv("MERROWGATE_DB", str(tmp_path / "reviews.db"))
    monkeypatch.setenv("MERROWGATE_ACCOUNTS", str(tmp_path / "auth.db"))
    module = runpy.run_path(str(Path(__file__).resolve().parents[1] / "app.py"))
    app = module["app"]
    reviews = module["REVIEWS"]
    slug = next(iter(reviews))
    creds = dict(username="tester", password=secrets.token_urlsafe(22))
    c = app.test_client()
    assert c.get("/").status_code == 403
    assert get(c, "/login").status_code == 200
    assert "data:" not in get(c, "/login").headers["Content-Security-Policy"]
    assert "img-src 'self' data:" in get(c, "/signup").headers["Content-Security-Policy"]
    blocked(c, slug)
    assert post(c, "enroll", **creds, invite="wrong").status_code == 401
    d = post(c, "enroll", **creds, invite=invite).json
    assert d["qr"].startswith("data:image/png")
    otp = pyotp.parse_uri(d["provisioning_uri"])
    blocked(c, slug)
    first = otp.at(time.time())
    result = post(c, "confirm", code=first)
    codes = result.json["recovery_codes"]
    assert len(codes) == 8
    assert (
        post(
            app.test_client(),
            "enroll",
            username="another",
            password=creds["password"],
            invite=invite,
        ).status_code
        == 401
    )
    assert post(c, "logout").status_code == 200
    blocked(c, slug)
    assert post(c, "login", **creds).status_code == 200
    blocked(c, slug)
    assert post(c, "verify", code="wrong").status_code == 401
    assert post(c, "verify", code=first).status_code == 401
    now = time.time() + 35
    with patch("time.time", return_value=now):
        assert post(c, "verify", code=otp.at(now)).status_code == 200
        for path in [
            "/",
            "/reviews",
            "/history",
            "/account",
            "/about",
            "/founders",
            "/static/desk.js",
        ]:
            assert get(c, path).status_code == 200, path
        assert get(c, "/security").status_code == 200
        assert get(c, "/auth/security").json["remaining"] == 8
        assert b"Sign out" in get(c, "/").data
        for slug in reviews:
            assert (
                c.post(
                    "/preview/" + slug, base_url=url, headers={"Origin": url, "X-Merrowgate": "1"}, json={}
                ).status_code
                == 200
            )
        assert not (tmp_path / "reviews.db").exists()
        workspace, = app.config["WORKSPACES"].glob("*.sqlite3")
        with sqlite3.connect(workspace) as db:
            rows = db.execute("select id from runs").fetchall()
        db.close()
        assert len(rows) == 12
        detail = "/history/" + rows[0][0]
        assert get(c, detail).status_code == 200
        assert get(c, detail + "/receipt").status_code == 200
        other = app.test_client()
        post(other, "login", **creds)
        assert post(other, "verify", code=codes[0]).status_code == 200
        assert get(c, detail + "/receipt").status_code == 401
        blocked(c, slug)
        assert get(other, "/").status_code == 200
        assert post(other, "logout-all").status_code == 200
        blocked(other, slug)
        post(other, "login", **creds)
        assert post(other, "verify", code=codes[0]).status_code == 401
        assert post(other, "verify", code=codes[1]).status_code == 429
    now += 310
    with patch("time.time", return_value=now):
        post(other, "login", **creds)
        assert post(other, "verify", code=codes[1]).status_code == 200
    with patch("time.time", return_value=now + 901):
        blocked(other, slug)
