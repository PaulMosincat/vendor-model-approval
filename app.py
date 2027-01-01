"""Local synthetic review desk. Verification compares names only."""
import os
import time
import sqlite3
import runpy
from history import save_review, get_review, overview
import json
from pathlib import Path
from uuid import uuid4

from flask import Flask, abort, redirect, render_template, request

app = Flask(__name__, root_path=str(Path(__file__).resolve().parent))
app.config["DATABASE"] = os.getenv("MERROWGATE_DB") or Path.home() / ".merrowgate" / "reviews.sqlite3"
ROOT = Path(__file__).resolve().parent / "notes/Development/Week-04"
SCORING = runpy.run_path(str(ROOT.parent / "Week-06/Mustafa/comparison.py"))
EXAMPLES = {}
for source in ("Paul/examples.json", "Mustafa/additional_reports.json"):
    EXAMPLES.update(json.loads((ROOT / source).read_text(encoding="utf-8-sig")))

# Stable, human-facing aliases distinguish three identically named fixtures.
NAMES = {
    "T02": "Online transfers · domestic",
    "T07": "Online transfers · regional",
    "T08a": "Online transfers · international",
}
REVIEWS = {}
CASE = {}
for key in ("T03", "T01", "T02", "T04", "T05", "T06", "T07", "T08a", "T08b", "T10", "T11", "S05a"):
    example = EXAMPLES[key]
    name = NAMES.get(key, example["review"])
    slug = name.lower().replace(" · ", "-").replace(" ", "-")
    CASE[slug] = key
    REVIEWS[slug] = (name, example)


def setup(slug):
    if slug not in REVIEWS:
        abort(404)
    name, row = REVIEWS[slug]
    return dict(name=name, batch=row["batch_id"], limit=row["bank_miss_limit"],
                baseline=row["versions"]["baseline"], requested=row["versions"]["requested"])


@app.after_request
def no_cache(response):
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Frame-Options"] = "DENY"
    if app.config["AUTHENTICATED"] and request.path.startswith("/auth/"):
        return response
    images = "img-src 'self' data:" if request.endpoint == "signup" else "img-src 'self'"
    response.headers["Content-Security-Policy"] = (
        f"default-src 'self'; {images}; form-action 'self'; object-src 'none'; "
        "base-uri 'none'; frame-ancestors 'none'"
    )
    return response


# A partly configured protected desk must never silently start the public demo.
auth_settings = ("MERROWGATE_ACCOUNTS", "MERROWGATE_INVITE_HASH",
                 "MERROWGATE_SESSION_KEY", "MERROWGATE_SEED_KEY")
mode = os.getenv("MERROWGATE_AUTH", "1" if any(k in os.environ for k in auth_settings) else "0")
if mode not in ("0", "1"):
    raise RuntimeError("MERROWGATE_AUTH must be 0 or 1")
app.config["AUTHENTICATED"] = mode == "1"
if app.config["AUTHENTICATED"]:
    accounts = Path(os.getenv("MERROWGATE_ACCOUNTS") or Path.home() / ".merrowgate/accounts.sqlite3")
    if accounts.resolve() == Path(app.config["DATABASE"]).resolve():
        raise RuntimeError("Use separate files for accounts and reviews")
    app.config["WORKSPACES"] = accounts.with_name(accounts.name + ".reviews")
    service = runpy.run_path(str(ROOT.parent / "Week-09/Mustafa/auth_service.py"))
    service["create_app"](accounts, dashboard=app, invite_hash=os.getenv("MERROWGATE_INVITE_HASH"),
                          clock=lambda: time.time())

    @app.before_request
    def require_reviewer():
        if request.endpoint in {None, "login", "signup"}:
            return
        if request.endpoint == "static" and request.view_args["filename"] in {
            "desk.css", "account.css", "account.js", "bridge.svg"
        }:
            return
        # Auth API handlers validate their ticket inside the same transaction as each action.
        if request.endpoint in {"start", "confirm", "verify", "logout", "profile",
                                "security_status", "replace_recovery"}:
            return
        if not app.extensions["merrowgate_authenticate"]():
            if request.method == "POST" or request.endpoint in {"receipt", "static"}:
                return {"error": "Sign in required."}, 401
            return redirect("/login", 303)

    @app.get("/security")
    def security_settings():
        return render_template("security.html")

    @app.get("/login")
    @app.get("/signup", endpoint="signup")
    @app.get("/account", endpoint="account")
    @app.get("/profile", endpoint="account")
    def login():
        return render_template("account.html", screen=request.endpoint)


def render_ledger(data, **context):
    rows = data["rows"]
    latest = get_review(rows[0]["id"]) if rows else None
    return render_template("dashboard.html", latest=latest, **context, **data)


@app.get("/founders")
def founders():
    return render_template("founders.html")


@app.get("/history/<run_id>/receipt")
def receipt(run_id):
    saved = get_review(run_id)
    if saved is None:
        abort(404)
    fields = ("run_id", "completed", "mode", "synthetic", "status", "reported",
              "decision", "reason", "action", "info")
    data = {key: saved[key] for key in fields}
    if saved["counts"] is not None:
        data["counts"] = saved["counts"]
    return data, 200, {"Content-Disposition": f'attachment; filename="review-{run_id}.json"'}


@app.get("/about")
def about():
    return render_template("about.html")


@app.get("/")
def dashboard():
    return render_ledger(overview(5), queue=REVIEWS)


@app.get("/history")
def history():
    selected = request.args.get("decision", "")
    if selected not in ("", "Approve", "Review", "Block"):
        abort(404)
    data = overview(-1)
    if selected:
        data["rows"] = [row for row in data["rows"] if row["decision"] == selected]
    return render_ledger(data, archive=True, selected=selected)


@app.get("/history/<run_id>")
def detail(run_id):
    record = get_review(run_id)
    if record is None:
        abort(404)
    return render_template("detail.html", **record)


@app.errorhandler(sqlite3.Error)
@app.errorhandler(OSError)
def unavailable(error):
    return "Review storage unavailable. Check the local database and retry.", 503


@app.get("/reviews")
def index():
    return render_template("index.html", active=request.args.get("case"), reviews={k: setup(k) for k in REVIEWS})


def inputs(case, info):
    """Change private inputs for negative controls, never the expected decision."""
    batch = info["batch"]
    labels = SCORING["bank_labels"](batch)
    baseline = SCORING["model_batch"](batch, info["baseline"])
    if case == "T11":
        candidate = dict(batch_id=batch, version="fraud-v2-all",
                         rows=[[key, 1] for key, _ in labels["rows"]])
    else:
        candidate = SCORING["model_batch"](batch, SCORING["UPDATE"])
    if case == "T02":
        candidate = baseline
    elif case == "T06":
        candidate["version"] = None
        baseline = None
    elif case == "T04":
        baseline = None
    elif case == "T07":
        candidate["rows"][-1][0] = "R999"
    elif case == "T08a":
        labels["rows"][0] = (labels["rows"][0][0], None)
    elif case == "S05a":
        candidate["rows"].append(candidate["rows"][0])
    return labels, baseline, candidate


def recommend(counts, limit):
    old, new = counts["baseline"], counts["requested"]
    if new["misses"] > limit:
        return ("Block", f"The update missed {new['misses']} cases, {new['misses'] - limit} above the bank limit of {limit}.",
                "Request a corrected update.")
    increases = [
        f"{title} increased from {old[key]} to {new[key]}."
        for key, title in [("misses", "Misses"), ("false_alarms", "False alarms")]
        if new[key] > old[key]
    ]
    if increases:
        return "Review", " ".join(increases), "Investigate the regression before release."
    reason = "Within the bank limit. Neither count increased."
    if new["misses"] < old["misses"]:
        reason = f"Misses fell from {old['misses']} to {new['misses']} without more false alarms."
    elif new == old and new["misses"] == limit:
        reason = f"Misses stayed at the limit of {limit} and false alarms were unchanged."
    return "Approve", reason, "Send for human sign-off."


@app.post("/preview/<slug>")
def preview(slug):
    info = setup(slug)
    labels, baseline, candidate = inputs(CASE[slug], info)
    result = SCORING["evaluate"](info["batch"], info["limit"], info["requested"],
                                 labels, baseline, candidate)
    status = result["verification"]["status"]
    counts = result.get("aggregate_counts")
    reported = candidate.get("version") if isinstance(candidate, dict) else None
    if not isinstance(reported, str) or not reported.strip():
        reported = None
    if status != "Match":
        counts = None
        decision = "Block"
        if status == "Mismatch":
            reason = f"The bank requested {info['requested']} and received {candidate['version']}."
        else:
            reason = "The vendor omitted the version." if reported is None else "Missing requested version."
        action = "Request a corrected run with the requested version."
    elif counts is None:
        decision = "Review"
        reason = {
            "Missing or incorrect baseline.": "Baseline results are missing.",
            "Transaction IDs do not match.": "The update covers different transactions from the baseline.",
            "Missing or invalid value in bank labels.": "A bank label is missing.",
            "Missing or invalid bank limit.": "The bank limit is missing.",
            "Missing or duplicate ID in candidate predictions.": "A case ID is duplicated.",
        }.get(result["reason"], "The comparison evidence is incomplete.")
        action = "Correct the missing or inconsistent evidence and rerun."
    else:
        decision, reason, action = recommend(counts, info["limit"])
    record = dict(info=info, slug=slug, run_id=str(uuid4()), status=status,
                  reported=reported, decision=decision, reason=reason, action=action, counts=counts)
    save_review(**record)
    return render_template("result.html", **record)
