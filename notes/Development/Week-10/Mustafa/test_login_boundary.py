"""Verify the handoff from the Week 9 authentication service."""
import secrets
import sqlite3
from pathlib import Path

import pyotp
from cryptography.fernet import Fernet


def test_full_login_required(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[2] / "Week-09" / "Mustafa"))
    import auth_service

    for key in ("MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY"):
        monkeypatch.setenv(key, Fernet.generate_key().decode())
    from registry import install_registry

    now = 1800000000
    site = "https://localhost"
    db = tmp_path / "registry.db"
    app = auth_service.create_app(tmp_path / "auth.db", clock=lambda: now)
    app.config.update(SECRET_KEY=secrets.token_bytes(32), SESSION_COOKIE_SECURE=True)
    install_registry(app, db, site)
    conn = sqlite3.connect(db)
    conn.executescript("""INSERT INTO members VALUES ('demo-user','submitter');
                          INSERT INTO vendors VALUES ('north','demo-user');""")
    conn.close()
    client = app.test_client()

    def post(path, token="", **body):
        return client.post(path, base_url=site, json=body, headers={
            "Origin": site, "X-Merrowgate": "1", "X-CSRFToken": token})

    def csrf():
        return client.get("/registry/csrf", base_url=site)

    setup = post("/auth/enroll", username="demo-user", password=secrets.token_urlsafe(24))
    otp = pyotp.parse_uri(setup.json["provisioning_uri"])
    assert csrf().status_code == 401
    assert post("/auth/confirm", code=otp.at(now)).status_code == 200
    token = csrf().json["token"]
    record = dict(vendor_id="north", model_id="cards", version="v1", label="Demo")
    assert post("/registry", **record).status_code == 403
    assert post("/registry", token, **record).status_code == 201
    assert post("/auth/logout").status_code in (200, 204)
    assert csrf().status_code == 401
    assert post("/registry/1/archive", token).status_code == 401
