"""Local Week 5 preview. No scoring, external services or customer data."""
import json
from pathlib import Path
from uuid import uuid4

from flask import Flask, abort, render_template, request

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent / "notes/Development/Week-04"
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
for key in ("T03", "T01", "T02", "T04", "T05", "T06", "T07", "T08a", "T08b", "T10", "T11", "S05a"):
    example = EXAMPLES[key]
    name = NAMES.get(key, example["review"])
    slug = name.lower().replace(" · ", "-").replace(" ", "-")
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
    response.headers["Content-Security-Policy"] = "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
    return response


@app.get("/")
def index():
    return render_template("index.html", reviews={k: setup(k) for k in REVIEWS})


@app.post("/preview/<slug>")
def preview(slug):
    info = setup(slug)
    row = REVIEWS[slug][1]
    v = row["versions"]
    status = "Missing" if not all((v["reported"], v["requested"])) else (
        "Match" if v["reported"] == v["requested"] else "Mismatch")
    if status != row["verification"]["status"]:
        abort(409)
    evaluated = row["evaluation_status"] == "Evaluated"
    if evaluated and status != "Match":
        abort(409)
    # Render only explicitly permitted fields. Never pass a fixture to the browser.
    return render_template(
        "result.html", info=info, slug=slug, run_id=uuid4(), status=status,
        reported=v["reported"], decision=row["decision"], reason=row["reason"],
        action=row["next_action"], counts=row["aggregate_counts"] if evaluated else None,
    )
