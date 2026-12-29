import re

import pytest

from app import app
from history import overview


@pytest.mark.parametrize("slug,counts", [
    ("card-payments", True),
    ("online-transfers-domestic", False),
    ("wire-transfers", False),
])
def test_read_back_saved_review(slug, counts):
    result = app.test_client().post("/preview/" + slug)
    run = re.search(r'data-run="([^"]+)"', result.text)[1]
    fresh = app.test_client()
    url = f"/history/{run}/receipt"
    assert url in fresh.get(f"/history/{run}").text
    res = fresh.get(url)
    assert res.status_code == 200 and "attachment" in res.headers["Content-Disposition"]
    assert res.json["run_id"] == run and res.json["decision"] in result.text
    assert ("counts" in res.json) == counts
    if counts:
        assert res.json["counts"]["requested"]["misses"] == 4
    assert fresh.get("/history/unknown/receipt").status_code == 404
    with app.app_context():
        assert overview(1)["total"] == 1


def test_founders():
    client = app.test_client()
    assert 'href="/founders"' in client.get("/about").text
    page = client.get("/founders")
    assert page.status_code == 200
    assert "Paul Mosincat" in page.text and "Mustafa Hasan" in page.text
    assert 'href="https://www.linkedin.com/in/paul-mosincat-iit"' in page.text
    assert 'href="https://www.linkedin.com/in/mustafahasaniit/"' in page.text
    for fact in ("Product and Engineering", "Security and Policy", "Illinois Tech", "QuickSlot Health", "CGI", "FORGE"):
        assert fact in page.text
