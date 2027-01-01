"""Integration at the same HTTPS origin used by the review desk."""
import hashlib
import runpy
import secrets
import re
from pathlib import Path

import pyotp
import pytest
from cryptography.fernet import Fernet

URL = "https://localhost"
APP = Path(__file__).resolve().parents[1] / "app.py"


def post(c, path, **data):
    return c.post(path, base_url=URL, json=data, headers={"Origin": URL, "X-Merrowgate": "1"})


def get(c, path):
    return c.get(path, base_url=URL)


@pytest.fixture
def desk(tmp_path, monkeypatch):
    monkeypatch.setenv("MERROWGATE_AUTH", "1")
    monkeypatch.setenv("MERROWGATE_DB", str(tmp_path / "legacy.db"))
    monkeypatch.setenv("MERROWGATE_ACCOUNTS", str(tmp_path / "accounts.db"))
    invite = secrets.token_urlsafe(32)
    monkeypatch.setenv("MERROWGATE_INVITE_HASH", hashlib.sha256(invite.encode()).hexdigest())
    for key in ("MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY"):
        monkeypatch.setenv(key, Fernet.generate_key().decode())
    app = runpy.run_path(str(APP))["app"]
    app.test_invite = invite
    return app


def test_missing_secret(desk, monkeypatch):
    for key in ("MERROWGATE_INVITE_HASH", "MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY"):
        with monkeypatch.context() as m:
            m.delenv("MERROWGATE_AUTH")
            m.delenv(key)
            with pytest.raises(RuntimeError, match=key):
                runpy.run_path(str(APP))


def enroll(c, name):
    credentials = dict(username=name, password=secrets.token_urlsafe(24))
    uri = post(c, "/auth/enroll", invite=c.application.test_invite, **credentials).json["provisioning_uri"]
    code = pyotp.parse_uri(uri).now()
    codes = post(c, "/auth/confirm", code=code).json["recovery_codes"]
    return credentials, code, codes[0]


def test_review_access(desk, tmp_path):
    c = desk.test_client()
    assert c.get("/reviews").status_code == 403
    assert get(c, "/about").status_code == 303
    profile = get(c, "/auth/profile")
    assert profile.status_code == 401
    assert "default-src 'none'" in profile.headers["Content-Security-Policy"]
    assert get(c, "/reviews").location == "/login"
    credentials, used, recovery = enroll(c, "demo-user")
    preview = "/preview/online-transfers-domestic"
    result = post(c, preview)
    url = re.search(r'href="(/history/[^"]+)"', result.text)[1]
    receipt = url + "/receipt"
    assert "counts" not in get(c, receipt).json
    assert get(c, receipt).json["mode"] == "Simulated verification"
    # A different disposable workspace with the same account name has no access.
    import os
    from unittest.mock import patch
    with patch.dict(os.environ, MERROWGATE_ACCOUNTS=str(tmp_path / "other.db")):
        second = runpy.run_path(str(APP))["app"]
    second.test_invite = desk.test_invite
    other = second.test_client()
    enroll(other, "demo-user")
    assert url not in get(other, "/history").text
    assert get(other, url).status_code == get(other, receipt).status_code == 404
    assert not (tmp_path / "legacy.db").exists()
    post(c, "/auth/logout")
    assert post(c, "/auth/login", **credentials).status_code == 200
    for path in ("/", "/history", url, "/reviews", "/profile"):
        assert get(c, path).location == "/login"
    assert get(c, receipt).status_code == post(c, preview).status_code == 401
    for code in ("invalid", used):
        assert post(c, "/auth/verify", code=code).status_code == 401
    assert post(c, "/auth/verify", code=recovery).status_code == 200
    assert get(c, url).status_code == 200
    copied = desk.test_client()
    copied.set_cookie("__Host-merrowgate", c.get_cookie("__Host-merrowgate").value)
    assert post(c, "/auth/logout").status_code == 200
    for client in (c, copied):
        assert get(client, url).location == "/login"
        assert get(client, receipt).status_code == 401
    post(c, "/auth/login", **credentials)
    assert post(c, "/auth/verify", code=recovery).status_code == 401
