import sqlite3
import subprocess
import sys
import os
import re

from app import app


def test_history_survives_new_client():
    client = app.test_client()
    assert "No saved reviews" in client.get("/").text
    for slug in ("card-payments", "online-transfers-domestic"):
        html = client.post("/preview/" + slug).text
        key = re.search(r'data-run="([^"]+)"', html)[1]
        detail = app.test_client().get("/history/" + key).text
        assert "Block" in detail and key in detail
        assert ("<table>" in detail) == (slug == "card-payments")
    assert "2 saved runs" in client.get("/").text
    assert client.get("/history").text.count('class="entry"') == 2
    assert client.get("/history/missing").status_code == 404
    with sqlite3.connect(app.config["DATABASE"]) as db:
        assert db.execute("SELECT count(*) FROM metrics").fetchone()[0] == 1
        assert "R001" not in " ".join(db.iterdump())


def test_unavailable_history(monkeypatch, tmp_path):
    monkeypatch.setitem(app.config, "DATABASE", tmp_path)
    client = app.test_client()
    assert client.get("/").status_code == 503
    result = client.post("/preview/card-payments")
    assert result.status_code == 503 and "data-run" not in result.text

def test_restart_preserves_saved_decision():
    env = dict(os.environ, MERROWGATE_DB=str(app.config["DATABASE"]))
    command = "from app import app; c=app.test_client(); "
    subprocess.run([sys.executable, "-c", command +
                    "assert c.post('/preview/card-payments').status_code == 200"],
                   env=env, check=True)
    subprocess.run([sys.executable, "-c", command +
                    "from history import overview; ctx=app.app_context(); ctx.push(); "
                    "key=overview(1)['rows'][0]['id']; "
                    "assert 'missed 4 cases' in c.get('/history/'+key).text"],
                   env=env, check=True)


def test_latest_evidence_and_filter_scope():
    client = app.test_client()
    assert 'class="summary"' not in client.get("/").text
    client.post("/preview/debit-card-purchases")
    client.post("/preview/online-transfers-domestic")
    latest = client.get("/").text
    assert 'class="bridge gap"' in latest and "Metrics withheld" in latest
    assert "Block · Online transfers" in latest and "False alarms" not in latest
    filtered = client.get("/history?decision=Approve").text
    assert "Approve · Debit card purchases" in filtered and "Metrics withheld" not in filtered
    assert "No matching reviews" in client.get("/history?decision=Review").text
    assert "2 saved runs" in client.get("/").text
