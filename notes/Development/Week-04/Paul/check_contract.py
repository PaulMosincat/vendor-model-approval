"""Week 4 fixture checks only. Run with Python's standard library."""
import json
import unittest
from copy import deepcopy
from pathlib import Path
from uuid import UUID

ROOT = Path(__file__).parent
CASES = json.loads((ROOT / "examples.json").read_text())
FIELDS = set("synthetic review run_id batch_id versions verification bank_miss_limit "
             "evaluation_status decision reason next_action".split())


def number(value):
    return type(value) is int and value >= 0


def text(value):
    return isinstance(value, str) and bool(value.strip())


class Contract(unittest.TestCase):
    def check_record(self, row):
        evaluated = row["evaluation_status"] == "Evaluated"
        self.assertEqual(set(row), FIELDS | ({"aggregate_counts"} if evaluated else set()))
        self.assertIs(row["synthetic"], True)
        for key in ("review", "batch_id", "reason", "next_action"):
            self.assertTrue(text(row[key]))
        self.assertEqual(str(UUID(row["run_id"])), row["run_id"])
        v = row["versions"]
        self.assertEqual(set(v), {"baseline", "requested", "reported"})
        self.assertTrue(text(v["baseline"]))
        for name in (v["requested"], v["reported"]):
            self.assertTrue(name is None or text(name))
        status = ("Missing" if None in (v["requested"], v["reported"]) else
                  "Match" if v["requested"] == v["reported"] else "Mismatch")
        self.assertEqual(row["verification"], {"mode": "Simulated verification", "status": status})
        limit = row["bank_miss_limit"]
        self.assertTrue(limit is None or number(limit))
        if not evaluated:
            self.assertEqual(row["evaluation_status"], "Not evaluated")
            self.assertEqual(row["decision"], "Review" if status == "Match" else "Block")
            return
        self.assertEqual(status, "Match")
        self.assertTrue(number(limit))
        counts = row["aggregate_counts"]
        self.assertEqual(set(counts), {"baseline", "requested"})
        for pair in counts.values():
            self.assertEqual(set(pair), {"misses", "false_alarms"})
            self.assertTrue(all(map(number, pair.values())))
        old, new = counts["baseline"], counts["requested"]
        expected = ("Block" if new["misses"] > limit else
                    "Review" if any(new[k] > old[k] for k in new) else "Approve")
        self.assertEqual(row["decision"], expected)

    def test_examples(self):
        self.assertEqual(len({r["run_id"] for r in CASES.values()}), len(CASES))
        for key, row in CASES.items():
            with self.subTest(case=key):
                self.check_record(row)
        sample = (ROOT / "README.md").read_text(encoding="utf8").split("```json")[1].split("```")[0]
        self.assertEqual(json.loads(sample), CASES["T02"])

    def test_no_hidden_data(self):
        for key in ("T02", "T06", "T04", "T08b", "S05a"):
            for field in ("aggregate_counts", "scores", "labels", "predictions"):
                with self.subTest(case=key, field=field), self.assertRaises(AssertionError):
                    self.check_record({**CASES[key], field: None})

    def test_invalid_decisions(self):
        for key, decision in [("T02", "Review"), ("T04", "Approve"), ("T03", "Review"),
                              ("T10", "Approve"), ("T11", "Approve"), ("T05", "Block")]:
            with self.subTest(case=key), self.assertRaises(AssertionError):
                self.check_record({**CASES[key], "decision": decision})

    def test_boundaries(self):
        self.check_record({**CASES["T01"], "bank_miss_limit": 0})
        for limit in (None, -1, False):
            with self.assertRaises(AssertionError):
                self.check_record({**CASES["T01"], "bank_miss_limit": limit})
        row = deepcopy(CASES["T06"])
        row["versions"]["requested"] = None
        self.check_record(row)
        row = deepcopy(CASES["T03"])
        row["aggregate_counts"]["requested"]["false_alarms"] = 1
        self.check_record(row)


if __name__ == "__main__":
    unittest.main(verbosity=2)
