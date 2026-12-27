"""Week 8: check the integrated routes and storage against independent hand counts."""
import json
import os
import re
import sqlite3
import subprocess
import sys
from html import unescape
from pathlib import Path
from uuid import UUID

import pytest
import app as desk

from app import CASE, app

# Expected values are independent of app.EXAMPLES. Metrics follow SQLite column order:
# current misses, current false alarms, update misses, update false alarms.
CASES = {
    "T01": ("Match", "Approve", 2, (1, 1, 0, 1), "Misses fell"),
    "T02": ("Mismatch", "Block", 2, None, "received fraud-v1"),
    "T03": ("Match", "Block", 2, (1, 0, 4, 0), "2 above the bank limit"),
    "T04": ("Match", "Review", 2, None, "Baseline results are missing"),
    "T05": ("Match", "Approve", 2, (2, 1, 2, 1), "stayed at the limit"),
    "T06": ("Missing", "Block", 2, None, "omitted the version"),
    "T07": ("Match", "Review", 2, None, "different transactions"),
    "T08a": ("Match", "Review", 2, None, "label is missing"),
    "T08b": ("Match", "Review", None, None, "limit is missing"),
    "T10": ("Match", "Review", 2, (1, 1, 2, 1), "Misses increased"),
    "T11": ("Match", "Review", 1, (2, 1, 0, 3), "False alarms increased"),
    "S05a": ("Match", "Review", 2, None, "duplicated"),
}


@pytest.fixture
def database(tmp_path, monkeypatch):
    path = tmp_path / "synthetic.sqlite3"
    monkeypatch.setitem(app.config, "DATABASE", path)
    return path


def submit(case):
    slug = next(key for key, value in CASE.items() if value == case)
    # These client-supplied fields must not control the decision or enter storage.
    response = app.test_client().post("/preview/" + slug, json={
        "bank_miss_limit": 99, "decision": "Approve", "scores": "PRIVATE_MARKER"})
    assert response.status_code == 200
    key = re.search(r'data-run="([^"]+)"', response.text)[1]
    assert str(UUID(key)) == key
    return key, response.text


def check_page(html, case, key):
    status, decision, limit, metrics, reason = CASES[case]
    assert f'data-run="{key}"' in html
    assert f'{decision} · ' in html and reason in html
    assert "Simulated verification · " + ("Passed" if status == "Match" else "Failed") in html
    assert "PRIVATE_MARKER" not in html
    if metrics is None:
        assert "Performance · Not evaluated" in html and "<table" not in html
    else:
        old_m, old_f, new_m, new_f = metrics
        values = re.findall(r"<td>(?:<b>)?(\d+)", html)
        assert list(map(int, values)) == [old_m, new_m, old_f, new_f]
        assert f"Bank miss limit · {limit}" in html


@pytest.mark.parametrize("case", CASES)
def test_screen_and_sqlite_agree(database, case):
    status, decision, limit, metrics, reason = CASES[case]
    key, html = submit(case)
    check_page(html, case, key)
    with sqlite3.connect(database) as db:
        tables = {row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert tables == {"runs", "metrics"}
        for table, columns in [("runs", "id completed decision name summary"),
                               ("metrics", "id old_m old_f new_m new_f")]:
            assert [r[1] for r in db.execute(f"PRAGMA table_info({table})")] == columns.split()
        saved, text = db.execute("SELECT decision,summary FROM runs WHERE id=?", (key,)).fetchone()
        summary = json.loads(text)
        assert set(summary) == set("schema synthetic mode info status reported reason action slug".split())
        assert set(summary["info"]) == set("name batch limit baseline requested".split())
        assert summary["synthetic"] is True and summary["mode"] == "Simulated verification"
        assert summary["info"]["limit"] == limit and summary["status"] == status
        assert saved == decision and reason in summary["reason"]
        assert summary["reason"] in unescape(html) and summary["action"] in unescape(html)
        rows = db.execute("SELECT old_m,old_f,new_m,new_f FROM metrics WHERE id=?", (key,)).fetchall()
        assert rows == ([] if metrics is None else [metrics])
        dump = " ".join(db.iterdump())
        assert not re.search(r"PRIVATE_MARKER|R\d{3}|amount_usd|new_device|failed_logins_1h", dump)


def test_four_saved_outcomes_survive_restart(database):
    ids = {}
    for case in ("T03", "T02", "T04", "T05"):
        key, html = submit(case)
        check_page(html, case, key)
        ids[case] = key
    assert len(set(ids.values())) == 4
    with sqlite3.connect(database) as db:
        before = list(db.iterdump())
        reasons = {key: json.loads(text)["reason"] for key, text in db.execute("SELECT id,summary FROM runs")}
    # A different Python process imports Flask afresh and opens the same disposable file.
    script = """
import json, sys
from app import app
client = app.test_client()
history = client.get('/history')
assert history.status_code == 200
pages = {}
for key in sys.argv[1:]:
    assert key in history.text
    response = client.get('/history/' + key)
    assert response.status_code == 200
    pages[key] = response.text
assert '4 saved runs' in client.get('/').text
print(json.dumps(pages))
"""
    output = subprocess.check_output(
        [sys.executable, "-B", "-c", script, *ids.values()],
        cwd=Path(__file__).resolve().parents[4],
        env=dict(os.environ, MERROWGATE_DB=str(database)), text=True)
    reopened = json.loads(output)
    for case, key in ids.items():
        check_page(reopened[key], case, key)
        assert reasons[key] in unescape(reopened[key])
    with sqlite3.connect(database) as db:
        assert list(db.iterdump()) == before


def test_failed_save_never_displays_a_completed_review(database, monkeypatch):
    monkeypatch.setitem(app.config, "DATABASE", database.parent)  # Directory, not a database file.
    response = app.test_client().post("/preview/card-payments")
    assert response.status_code == 503
    assert "data-run=" not in response.text and 'id="decision"' not in response.text


def test_review_pages_keep_browser_protections(database):
    client = app.test_client()
    result = client.post("/preview/card-payments")
    assert result.status_code == 200
    key = re.search(r'data-run="([^"]+)"', result.text)[1]
    for page in (result, client.get("/"), client.get("/reviews"),
                 client.get("/history"), client.get("/history/" + key)):
        assert page.status_code == 200
        assert page.cache_control.no_store
        directives = {part.strip() for part in page.headers["Content-Security-Policy"].split(";")}
        assert {"default-src 'self'", "frame-ancestors 'none'",
                "base-uri 'none'", "object-src 'none'"} <= directives


@pytest.mark.parametrize("case", ["T03", "T02"])
def test_private_model_data_stays_out_of_history(database, monkeypatch, caplog, case):
    original = desk.inputs
    marker = "SYNTHETIC_PRIVATE_SCORE_8472"

    def marked_inputs(*args):
        labels, baseline, candidate = original(*args)
        candidate = {**candidate, "scores": [marker], "raw_error": marker}
        return labels, baseline, candidate

    monkeypatch.setattr(desk, "inputs", marked_inputs)
    caplog.set_level("DEBUG")
    key, html = submit(case)
    check_page(html, case, key)
    assert marker not in html
    client = app.test_client()
    for path in ("/", "/history", "/history/" + key):
        page = client.get(path)
        assert page.status_code == 200 and marker not in page.text
    with sqlite3.connect(database) as db:
        assert marker not in " ".join(db.iterdump())
    assert marker not in caplog.text
