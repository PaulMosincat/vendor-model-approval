"""Two deterministic synthetic fraud scorecards. All outputs are server-side only."""
import csv
from dataclasses import dataclass
from pathlib import Path

DATA = Path(__file__).with_name("transactions.csv")
BASELINE = "fraud-v1"
UPDATE = "fraud-v2"
FLAG_AT = 50  # Risk points per transaction, unrelated to the bank's batch miss limit.


@dataclass(frozen=True)
class Features:
    channel: str
    amount_usd: int
    new_device: int
    prior_payments_10m: int
    failed_logins_1h: int

    def __post_init__(self):
        if self.channel not in ("gift_card", "transfer", "transit"):
            raise ValueError("Unknown transaction channel")
        numbers = (self.amount_usd, self.new_device, self.prior_payments_10m,
                   self.failed_logins_1h)
        if any(type(n) is not int or n < 0 for n in numbers):
            raise ValueError("Features must be nonnegative integers")
        if self.amount_usd == 0 or self.new_device > 1:
            raise ValueError("Expected a positive amount and a binary device flag")


@dataclass(frozen=True)
class Prediction:
    case_id: str
    score: int

    @property
    def flag(self):
        return int(self.score >= FLAG_AT)


def load_batch(batch_id):
    """Load features only. IDs are local to a batch and never enter the score."""
    cases = {}
    with DATA.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if row["batch"] != batch_id:
                continue
            key = row["id"]
            if not key.strip() or key in cases:
                raise ValueError("Missing or duplicate transaction ID")
            cases[key] = Features(row["channel"], int(row["amount_usd"]),
                                  int(row["new_device"]), int(row["prior_payments_10m"]),
                                  int(row["failed_logins_1h"]))
    if not cases:
        raise ValueError("Unknown or empty synthetic batch")
    return cases


def context(x):
    return 5 * (x.new_device + (x.amount_usd >= 500) + (x.channel == "gift_card"))


def score_v1(x):
    """The current model emphasizes payment frequency."""
    return min(100, context(x) + 10 * x.prior_payments_10m + 5 * x.failed_logins_1h)


def score_v2(x):
    """The proposed model gives more weight to unsuccessful sign-ins."""
    return min(100, context(x) + 5 * x.prior_payments_10m + 15 * x.failed_logins_1h)


def predict(batch_id, version):
    if version == BASELINE:
        score = score_v1
    elif version == UPDATE:
        score = score_v2
    else:
        raise ValueError("Unsupported model version")
    return tuple(Prediction(key, score(x)) for key, x in load_batch(batch_id).items())


def model_response(batch_id, version):
    """Private Week 4 evaluator input. Never return this object to the browser."""
    rows = [[p.case_id, p.flag] for p in predict(batch_id, version)]
    return {"version": version, "rows": rows}


if __name__ == "__main__":
    for batch in ("SYN-01", "SYN-05", "SYN-10", "M01", "SYN-100"):
        for version in (BASELINE, UPDATE):
            predictions = predict(batch, version)
            print(f"{batch:8} {version}: {len(predictions):3} transactions scored")
