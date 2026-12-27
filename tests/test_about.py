"""Keep the public example consistent with the synthetic review."""
from app import app
from history import overview


def test_about_example_matches_card_payments():
    client = app.test_client()
    page = client.get("/about")
    assert page.status_code == 200
    assert "artificial payment records" in page.text and "Simulated verification" in page.text
    with app.app_context():
        assert overview(1)["total"] == 0
    assert 'href="/reviews?case=card-payments"' in page.text
    result = client.post("/preview/card-payments").text
    assert "Block the update" in page.text and "Block · Card payments" in result
    assert "The bank allows up to two missed fraud cases" in page.text and "Bank miss limit · 2" in result
    assert "Current model</span><b>1</b>" in page.text
    assert "Proposed update</span><b>4</b>" in page.text
    assert "Missed fraud</th><td>1</td><td><b>4</b>" in result

def test_story_reveals_policy_without_submitting_a_review():
    page = app.test_client().get("/about").text
    assert 'Synthetic data' not in page
    assert page.index('The risk for banks') < page.index('How Merrowgate helps') < page.index('Card payments demo') < page.index('<details')
    assert '<form' not in page
