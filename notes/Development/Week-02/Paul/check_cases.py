"""Check synthetic Week 2 decisions against the approved Week 1 reference."""
from pathlib import Path
from runpy import run_path
import unittest

ROOT = Path(__file__).resolve().parents[2]
decide = run_path(str(ROOT / "Week-01/Paul/check_proposal.py"))["decide"]


def batch(prefix, old, new, size=6, fraud=3):
    ids = [f"{prefix}-{i:03}" for i in range(size)]
    labels = {key: int(i < fraud) for i, key in enumerate(ids)}
    # Clear the first n fraud rows, flag remaining fraud, clear legitimate rows.
    def predictions(n):
        return {key: int(n <= i < fraud) for i, key in enumerate(ids)}
    return dict(expected="fraud-v2", reported="fraud-v2", labels=labels,
                baseline=predictions(old), update=predictions(new), limit=2)


def evaluate_response(bank, response):
    """Single-batch planning reference. Only the bank supplies policy fields."""
    version = response.get("version")
    if not bank["expected"] or version != bank["expected"]:
        return "Block", None
    predictions = {}
    for key, flag in response.get("rows", []):
        if not key or key in predictions:
            return "Review", None
        predictions[key] = flag
    return decide(bank["expected"], version, bank["labels"], bank["baseline"],
                  predictions, bank["limit"])


class WeekTwo(unittest.TestCase):
    def test_duplicate_ids_stop_before_counting(self):
        bank = batch("S05", 1, 0)
        rows = list(bank["update"].items())
        self.assertEqual(evaluate_response(bank, dict(version="fraud-v2", rows=rows)),
                         ("Approve", (1, 0)))
        for repeated in (rows[0], (rows[0][0], 0)):
            response = dict(version="fraud-v2", rows=rows + [repeated])
            self.assertEqual(evaluate_response(bank, response), ("Review", None))
            response["version"] = "fraud-v1"
            self.assertEqual(evaluate_response(bank, response), ("Block", None))

    def test_only_bank_controls_limit(self):
        bank = batch("SYN-100", 1, 4, 100, 20)
        response = dict(version="fraud-v2", rows=list(bank["update"].items()), limit=99)
        self.assertEqual(evaluate_response(bank, response), ("Block", (1, 4)))
        bank["limit"] = None
        self.assertEqual(evaluate_response(bank, response), ("Review", None))
        bank = batch("T05", 2, 2)
        response.update(rows=list(bank["update"].items()), limit=0)
        self.assertEqual(evaluate_response(bank, response), ("Approve", (2, 2)))

    def check_complete(self, case, decision, misses, alarms):
        self.assertEqual(decide(**case), (decision, misses))
        actual = tuple(sum(label == 0 and case[model][key] == 1
                           for key, label in case["labels"].items())
                       for model in ("baseline", "update"))
        self.assertEqual(actual, alarms)

    def test_comparisons(self):
        for name, old, new, outcome in [
            ("T01", 1, 0, "Approve"), ("T05", 2, 2, "Approve"),
            ("T10", 1, 2, "Review")
        ]:
            with self.subTest(case=name):
                self.check_complete(batch(name, old, new), outcome, (old, new), (0, 0))
        self.check_complete(batch("SYN-100", 1, 4, 100, 20), "Block", (1, 4), (0, 0))

    def test_withheld_counts(self):
        for name, result in [("T02", "Block"), ("T04", "Review"), ("T06", "Block"),
                             ("T07", "Review"), ("T08a", "Review"), ("T08b", "Review")]:
            with self.subTest(case=name):
                case = batch(name, 1, 0)
                if name == "T02":
                    case["reported"] = "fraud-v1"
                elif name == "T04":
                    case["baseline"] = None
                elif name == "T06":
                    case.update(reported=None, baseline=None)
                elif name == "T07":
                    case["update"]["other"] = case["update"].pop("T07-000")
                elif name == "T08a":
                    case["labels"]["T08a-000"] = None
                else:
                    case["limit"] = None
                self.assertEqual(decide(**case), (result, None))

    def test_t11(self):
        ids = ("A1", "A2", "B1", "B2", "C1", "C2")
        case = dict(expected="fraud-v2-all", reported="fraud-v2-all", limit=1,
                    labels=dict(zip(ids, [1, 0, 1, 0, 1, 0])),
                    baseline=dict(zip(ids, [0, 0, 1, 1, 0, 0])),
                    update=dict.fromkeys(ids, 1))
        self.check_complete(case, "Review", (2, 0), (1, 3))


if __name__ == "__main__":
    unittest.main(verbosity=2)
