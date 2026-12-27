from uuid import UUID

from app import app, EXAMPLES, REVIEWS


def test_setup_only():
    page = app.test_client().get("/reviews").text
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


def test_version_failures_skip_comparison_and_recommendation(monkeypatch):
    import app as desk

    def forbidden(*args):
        raise AssertionError("Evaluation must not run")

    monkeypatch.setitem(desk.SCORING["evaluate"].__globals__, "compare_verified", forbidden)
    monkeypatch.setattr(desk, "recommend", forbidden)
    client = app.test_client()
    for slug in ("online-transfers-domestic", "atm-withdrawals"):
        response = client.post("/preview/" + slug)
        assert response.status_code == 200
        assert "Block" in response.text and "Failed" in response.text
        assert "Not evaluated" in response.text
        assert all(x not in response.text for x in ("<table", "R001", "aggregate_counts", "scores"))


def test_live_decision_ignores_saved_outcome(monkeypatch):
    import app as desk

    row = EXAMPLES["T03"]
    monkeypatch.setitem(row, "decision", "Approve")
    monkeypatch.setitem(row, "aggregate_counts", {})
    client = app.test_client()
    html = client.post("/preview/card-payments").text
    assert "Block" in html and "missed 4 cases" in html
    monkeypatch.setitem(row, "bank_miss_limit", 4)
    html = client.post("/preview/card-payments").text
    assert "Review" in html and "Misses increased from 1 to 4" in html
    assert desk.recommend(dict(baseline=dict(misses=1, false_alarms=0),
                               requested=dict(misses=3, false_alarms=1)), 2)[0] == "Block"
