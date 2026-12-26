"""Week 7 policy checks through the same Flask endpoint the reviewer uses."""
import pytest

from app import EXAMPLES, SCORING, app


@pytest.mark.parametrize(
    "limit, decision, reason",
    [
        (1, "Block", "1 above the bank limit of 1"),
        (2, "Approve", "Misses stayed at the limit of 2"),
        (3, "Approve", "Neither count increased"),
    ],
)
def test_unchanged_two_misses_follow_bank_limit(monkeypatch, limit, decision, reason):
    monkeypatch.setitem(EXAMPLES["T05"], "bank_miss_limit", limit)
    response = app.test_client().post(
        "/preview/mobile-wallet-payments", json={"bank_miss_limit": 0}
    )
    assert response.status_code == 200
    assert f"{decision} · Mobile wallet payments" in response.text
    assert reason in response.text


def test_false_alarm_increase_alone_requires_review(monkeypatch):
    # SYN-05 R005 is a legitimate transfer. Only the update now flags it.
    model_batch = SCORING["model_batch"]

    def extra_alarm(batch, version):
        response = model_batch(batch, version)
        if version == SCORING["UPDATE"]:
            row = next(row for row in response["rows"] if row[0] == "R005")
            assert row[1] == 0
            row[1] = 1
        return response

    monkeypatch.setitem(SCORING, "model_batch", extra_alarm)
    response = app.test_client().post("/preview/mobile-wallet-payments")
    assert response.status_code == 200
    assert "Review · Mobile wallet payments" in response.text
    assert "False alarms increased from 1 to 2." in response.text
    assert "Misses increased" not in response.text
