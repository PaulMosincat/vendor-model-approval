import pytest
import app as desk


@pytest.mark.parametrize("candidate", [None, [], {"version": "  "}, {"version": ["private"]}])
def test_unusable_response_blocks_without_disclosing_payload(monkeypatch, candidate):
    monkeypatch.setattr(desk, "inputs", lambda *_: (None, None, candidate))
    response = desk.app.test_client().post("/preview/card-payments")
    assert response.status_code == 200
    for text in ("Block", "Failed", "Reported Missing", "Not evaluated", "vendor omitted the version"):
        assert text in response.text
    assert "<table" not in response.text and "private" not in response.text
