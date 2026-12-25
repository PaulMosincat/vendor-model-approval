from uuid import UUID

from app import app, EXAMPLES, REVIEWS


def test_setup_only():
    page = app.test_client().get("/").text
    assert page.count("<option ") == 12
    assert len({name for name, _ in REVIEWS.values()}) == 12
    assert "data-run=" not in page and "Release recommendation" not in page
    assert all(row["reason"] not in page for row in EXAMPLES.values())


def test_all_examples():
    client = app.test_client()
    ids = set()
    for slug, (_, row) in REVIEWS.items():
        for _ in range(2):
            response = client.post("/preview/" + slug)
            assert response.status_code == 200
            html = response.text
            ids.add(UUID(html.split('data-run="')[1].split('"')[0]))
            assert row["decision"] in html and row["reason"] in html
            assert ("<table>" in html) == ("aggregate_counts" in row)
            if "aggregate_counts" not in row:
                assert "Not evaluated" in html and "False alarms" not in html
    assert len(ids) == 24


def test_missing_version_precedes_missing_evidence(monkeypatch):
    row = EXAMPLES["T06"]
    monkeypatch.setitem(row, "aggregate_counts", {"private": "score-marker"})
    html = app.test_client().post("/preview/atm-withdrawals").text
    assert "Block" in html and "Failed" in html and "Not evaluated" in html
    assert "score-marker" not in html and "<table" not in html


def test_unknown_review_and_vendor_override():
    client = app.test_client()
    assert client.post("/preview/unknown").status_code == 404
    html = client.post("/preview/card-payments", data={"bank_miss_limit": 99}).text
    assert "Block" in html and "Bank miss limit · 2" in html
