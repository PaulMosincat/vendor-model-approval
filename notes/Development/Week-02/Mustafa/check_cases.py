"""Check Week 2 examples against the agreed Week 1 reference, without running models."""
import csv
import runpy
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "Week-01" / "Paul" / "check_proposal.py"
decide = runpy.run_path(str(REFERENCE))["decide"]


def load_batches():
    batches = {}
    with (HERE / "cases.csv").open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            batch = batches.setdefault(row["batch"], {})
            key = row["id"]
            if not key or key in batch:
                raise ValueError(f"Missing or duplicate case ID: {row}")
            if not row["channel"] or int(row["amount_usd"]) <= 0:
                raise ValueError(f"Invalid transaction: {row}")
            if any(row[k] not in ("0", "1") for k in
                   ("new_device", "label", "baseline", "update")):
                raise ValueError(f"Invalid binary field: {row}")
            batch[key] = tuple(int(row[k]) for k in ("label", "baseline", "update"))
    return batches


BATCHES = load_batches()


def inputs(batch):
    return tuple({key: row[i] for key, row in BATCHES[batch].items()} for i in range(3))


class WeekTwo(unittest.TestCase):
    def test_complete_comparisons(self):
        self.assertEqual(set(BATCHES), {"SYN-01", "SYN-05", "SYN-10", "SYN-100", "M01"})
        for case, batch, misses, alarms, outcome in [
            ("T01", "SYN-01", (1, 0), (1, 1), "Approve"),
            ("T03", "SYN-100", (1, 4), (0, 0), "Block"),
            ("T05", "SYN-05", (2, 2), (1, 1), "Approve"),
            ("T10", "SYN-10", (1, 2), (1, 1), "Review"),
            ("Control", "M01", (2, 1), (1, 1), "Approve"),
            ("T11", "M01", (2, 0), (1, 3), "Review"),
        ]:
            with self.subTest(case=case):
                labels, base, update = inputs(batch)
                self.assertEqual((len(labels), sum(labels.values())),
                                 (100, 20) if case == "T03" else (6, 3))
                version = "fraud-v2"
                if case == "T11":
                    version = "fraud-v2-all"
                    update = dict.fromkeys(labels, 1)
                limit = 1 if batch == "M01" else 2
                self.assertEqual(decide(version, version, labels, base, update, limit),
                                 (outcome, misses))
                for i, model in enumerate((base, update)):
                    flagged = {k for k in model if model[k]}
                    fraud = {k for k in labels if labels[k]}
                    self.assertEqual(len(fraud - flagged), misses[i])
                    self.assertEqual(len(flagged - fraud), alarms[i])

    def test_skipped_comparisons(self):
        labels, base, update = inputs("SYN-01")
        wrong_ids = update.copy()
        wrong_ids["R999"] = wrong_ids.pop("R006")
        for case, reported, truth, old, new, limit, outcome in [
            ("T02", "fraud-v1", labels, base, base, 2, "Block"),
            ("T04", "fraud-v2", labels, None, update, 2, "Review"),
            ("T06", None, labels, None, update, 2, "Block"),
            ("T07", "fraud-v2", labels, base, wrong_ids, 2, "Review"),
            ("T08a", "fraud-v2", dict(labels, R002=None), base, update, 2, "Review"),
            ("T08b", "fraud-v2", labels, base, update, None, "Review"),
        ]:
            with self.subTest(case=case):
                self.assertEqual(decide("fraud-v2", reported, truth, old, new, limit),
                                 (outcome, None))

    def test_t09_reference_sequence_only(self):
        first = decide("fraud-v2", "fraud-v2", *inputs("SYN-100"), 2)
        labels, base, _ = inputs("SYN-01")
        second = decide("fraud-v2", "fraud-v1", labels, base, base, 2)
        self.assertEqual(first, ("Block", (1, 4)))
        self.assertEqual(second, ("Block", None))


if __name__ == "__main__":
    unittest.main(verbosity=2)
