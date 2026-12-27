"""Check the Week 7 rules with live Week 5 predictions and Week 6 validation."""
import json
import unittest
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
policy = run_path(str(HERE / "policy.py"))
decide = policy["decide"]
scoring = policy["scoring"]


def inputs(batch="SYN-01"):
    return dict(batch_id=batch, bank_limit=2, requested="fraud-v2",
                labels=scoring["bank_labels"](batch),
                baseline=scoring["model_batch"](batch, "fraud-v1"),
                candidate=scoring["model_batch"](batch, "fraud-v2"))


class PolicyTests(unittest.TestCase):
    def test_all_approved_records(self):
        week4 = HERE.parents[1] / "Week-04"
        examples = {}
        for file in ("Paul/examples.json", "Mustafa/additional_reports.json"):
            examples.update(json.loads((week4 / file).read_text(encoding="utf-8-sig")))
        self.assertEqual(len(examples), 12)
        for case, record in examples.items():
            with self.subTest(case=case):
                data = inputs(record["batch_id"])
                data["bank_limit"] = record["bank_miss_limit"]
                data["requested"] = record["versions"]["requested"]
                rows = data["candidate"]["rows"]
                if case == "T02":
                    data["candidate"] = data["baseline"]
                elif case == "T06":
                    data["baseline"] = None
                    data["candidate"]["version"] = None
                elif case == "T04":
                    data["baseline"] = None
                elif case == "T07":
                    rows[-1][0] = "R999"
                elif case == "T08a":
                    data["labels"]["rows"][1] = ("R002", None)
                elif case == "T11":
                    data["candidate"]["version"] = "fraud-v2-all"
                    for row in rows:
                        row[1] = 1
                elif case == "S05a":
                    rows.append(rows[0])
                result = decide(**data)
                for key in ("verification", "evaluation_status", "decision"):
                    self.assertEqual(result[key], record[key])
                self.assertEqual(result.get("aggregate_counts"), record.get("aggregate_counts"))
                if "aggregate_counts" not in record:
                    self.assertNotIn("aggregate_counts", result)
                self.assertTrue(result["reason"] and result["next_action"])

    def test_unchanged_at_and_around_limit(self):
        data = inputs("SYN-05")
        data["candidate"]["limit"] = 0
        for limit, expected in [(1, "Block"), (2, "Approve"), (3, "Approve")]:
            data["bank_limit"] = limit
            self.assertEqual(decide(**data)["decision"], expected)

    def test_two_misses_different_baselines(self):
        for batch, old, expected in [("SYN-05", 2, "Approve"), ("SYN-10", 1, "Review")]:
            result = decide(**inputs(batch))
            counts = result["aggregate_counts"]
            self.assertEqual(counts["baseline"]["misses"], old)
            self.assertEqual(counts["requested"]["misses"], 2)
            self.assertEqual(result["decision"], expected)

    def test_alarm_only_and_both_increases(self):
        data = inputs("SYN-05")
        rows = dict(data["candidate"]["rows"])
        rows["R005"] = 1
        data["candidate"]["rows"] = list(rows.items())
        result = decide(**data)
        self.assertEqual(result["decision"], "Review")
        self.assertEqual(result["reason"], "False alarms increased from 1 to 2.")
        rows["R002"] = 0
        data["candidate"]["rows"] = list(rows.items())
        self.assertEqual(decide(**data)["decision"], "Block")
        data["bank_limit"] = 3
        result = decide(**data)
        self.assertEqual(result["decision"], "Review")
        self.assertIn("Misses increased", result["reason"])
        self.assertIn("False alarms increased", result["reason"])

    def test_zero_limit_is_not_missing(self):
        data = inputs()
        for limit, expected in [(0, "Approve"), (None, "Review"), (False, "Review")]:
            data["bank_limit"] = limit
            result = decide(**data)
            self.assertEqual(result["decision"], expected)
        data = inputs("M01")
        data["bank_limit"] = 0
        self.assertEqual(decide(**data)["decision"], "Block")

    def test_missing_baseline_and_failed_verification(self):
        data = inputs()
        data["baseline"] = None
        result = decide(**data)
        self.assertEqual(result["decision"], "Review")
        self.assertIn("Baseline", result["reason"])
        self.assertNotIn("aggregate_counts", result)
        for candidate in (None, {}, {"version": " "}, {"version": "PRIVATE_MARKER"}):
            data["candidate"] = candidate
            result = decide(**data)
            self.assertEqual(result["decision"], "Block")
            self.assertEqual(result["evaluation_status"], "Not evaluated")
            self.assertNotIn("aggregate_counts", result)
            self.assertNotIn("PRIVATE_MARKER", json.dumps(result))

    def test_same_four_misses_when_bank_moves_limit(self):
        data = inputs("SYN-100")
        data["candidate"]["limit"] = 99
        blocked = decide(**data)
        self.assertEqual(blocked["decision"], "Block")
        self.assertIn("2 above", blocked["reason"])
        data["bank_limit"] = 4
        review = decide(**data)
        self.assertEqual(review["decision"], "Review")
        self.assertIn("1 to 4", review["reason"])
        self.assertEqual(blocked["aggregate_counts"], review["aggregate_counts"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
