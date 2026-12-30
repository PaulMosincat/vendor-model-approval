import os, sys, time, sqlite3
from pathlib import Path
from flask import request, abort, redirect, render_template, jsonify, g
from app import app

reviews = Path(os.environ["MERROWGATE_DB"]).resolve()
accounts = Path(os.environ["MERROWGATE_ACCOUNTS"]).resolve()
if accounts == reviews:
    raise RuntimeError("Use separate files for accounts and reviews")
if reviews.exists() and reviews.stat().st_size:
    # Never attach historical data to a new first enrollment.
    if not accounts.is_file():
        raise RuntimeError("Start with an empty review database")
    db = sqlite3.connect(accounts.as_uri() + "?mode=ro", uri=True)
    try:
        if not db.execute("SELECT 1 FROM users").fetchone():
            raise RuntimeError("Existing reviews require an established workspace")
    finally:
        db.close()
app.config.update(WEEK9_AUTH=True, DATABASE=reviews)
sys.path.insert(
    0, str(Path(__file__).resolve().parent / "notes/Development/Week-09/Mustafa")
)
from auth_service import create_app


# Register the gate after Week 9's ticket decoder. Flask runs response hooks in reverse.
def privacy(response):
    response.headers.update(
        {
            "Cache-Control": "no-store",
            "Referrer-Policy": "no-referrer",
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Content-Security-Policy": "default-src 'self'; img-src 'self' data:; base-uri 'none'; form-action 'self'; object-src 'none'; frame-ancestors 'none'",
        }
    )
    return response


app.after_request_funcs.setdefault(None, []).insert(0, privacy)
create_app(
    os.environ["MERROWGATE_ACCOUNTS"],
    dashboard=app,
    invite_hash=os.environ["MERROWGATE_INVITE_HASH"],
    clock=lambda: time.time(),
)
check = app.extensions["merrowgate_require_login"](lambda: None)


@app.before_request
def gate():
    if request.host != "127.0.0.1:8000":
        abort(400)
    if request.endpoint in {
        "signin",
        "start",
        "confirm",
        "verify",
        "profile",
        "logout",
    }:
        return
    if request.endpoint == "static" and request.view_args["filename"] in (
        "access.css",
        "access.js",
    ):
        return
    if (
        request.method == "POST"
        and request.headers.get("Origin") != "https://127.0.0.1:8000"
    ):
        abort(403)
    denied = check()
    if denied is not None:
        if request.method == "GET" and request.endpoint not in ("receipt", "static"):
            return redirect("/login", 303)
        return denied


@app.get("/login")
def signin():
    return render_template("access.html", account=False)


@app.get("/security")
def security_settings():
    return render_template("security.html")


@app.get("/account")
def account_page():
    return render_template("access.html", account=True)
