"""Run directly with Python 3 from any working directory."""
import json
import unittest
from copy import deepcopy
from unittest.mock import patch

if __package__:
    from . import comparison as c
else:
    import comparison as c


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.inputs = dict(batch_id="SYN-01", limit=2, requested=c.UPDATE,
                           labels=c.bank_labels("SYN-01"),
                           baseline=c.model_batch("SYN-01", c.BASELINE),
                           candidate=c.model_batch("SYN-01", c.UPDATE))

    def assert_incomplete(self, data):
        with patch.object(c, "count_errors") as counter:
            result = c.evaluate(**data)
            counter.assert_not_called()
        self.assertEqual(result["verification"]["status"], "Match")
        self.assertEqual(result["evaluation_status"], "Not evaluated")
        self.assertEqual(set(result), {"verification", "evaluation_status", "reason"})
        self.assertTrue(result["reason"])

    def test_live_models_against_approved_reports(self):
        reports = json.loads((c.WEEKS / "Week-04/Paul/examples.json").read_text(encoding="utf-8"))
        for case in ("T01", "T03", "T05", "T10"):
            with self.subTest(case=case):
                row = reports[case]
                result = c.run_batch(row["batch_id"], row["bank_miss_limit"])
                self.assertEqual(result, {k: row[k] for k in
                                 ("verification", "evaluation_status", "aggregate_counts")})

    def test_m01_and_separate_flag_all_fixture(self):
        old = {"misses": 2, "false_alarms": 1}
        self.assertEqual(c.run_batch("M01", 1)["aggregate_counts"],
                         {"baseline": old, "requested": {"misses": 1, "false_alarms": 1}})
        labels = c.bank_labels("M01")
        variant = {"version": "fraud-v2-all", "batch_id": "M01",
                   "rows": [[k, 1] for k, _ in labels["rows"]]}
        result = c.evaluate("M01", 1, variant["version"], labels,
                            c.model_batch("M01", c.BASELINE), variant)
        self.assertEqual(result["aggregate_counts"],
                         {"baseline": old, "requested": {"misses": 0, "false_alarms": 3}})

    def test_version_failure_skips_comparison_even_without_baseline(self):
        for requested, reported, status in [(c.UPDATE, c.BASELINE, "Mismatch"),
                                             (c.UPDATE, "FRAUD-V2", "Mismatch"),
                                             (c.UPDATE, None, "Missing"),
                                             (" ", c.UPDATE, "Missing"), (None, None, "Missing")]:
            with self.subTest(reported=reported), patch.object(c, "compare_verified") as spy:
                candidate = {"version": reported, "rows": "PRIVATE_MARKER"}
                result = c.evaluate("SYN-01", 2, requested, None, None, candidate)
                spy.assert_not_called()
                self.assertEqual(result, {"verification": {"mode": "Simulated verification",
                                                           "status": status},
                                          "evaluation_status": "Not evaluated"})

    def test_equal_ids_from_different_batches_are_rejected(self):
        for source in ("labels", "baseline", "candidate"):
            data = deepcopy(self.inputs)
            data[source]["batch_id"] = "SYN-10"
            self.assert_incomplete(data)

    def test_order_independent_and_uses_supplied_flags(self):
        expected = c.evaluate(**self.inputs)
        self.inputs["baseline"]["rows"].reverse()
        rows = self.inputs["candidate"]["rows"]
        rows.append(rows.pop(0))
        self.assertEqual(c.evaluate(**self.inputs), expected)
        # R001 is fraud. Changing only its flag must change only candidate misses.
        self.assertEqual(rows[-1], ["R001", 1])
        rows[-1][1] = 0
        expected["aggregate_counts"]["requested"]["misses"] += 1
        self.assertEqual(c.evaluate(**self.inputs), expected)

    def test_bad_rows_withhold_both_totals(self):
        for source in ("labels", "baseline", "candidate"):
            for bad in [("R999", 0), ("R002", 1), (" ", 1), ("R001", None),
                        ("R001", True), ("R001", 2), ("R001", "0"), ("R001", 0.5), ()]:
                with self.subTest(source=source, bad=bad):
                    data = deepcopy(self.inputs)
                    data[source]["rows"][0] = bad
                    self.assert_incomplete(data)
            data = deepcopy(self.inputs)
            data[source]["rows"].pop()
            self.assert_incomplete(data)
        for source in ("labels", "baseline", "candidate"):
            self.inputs[source]["rows"].pop()
        self.assert_incomplete(self.inputs)

    def test_bank_limit_and_missing_baseline(self):
        self.assert_incomplete({**self.inputs, "baseline": None})
        self.inputs["candidate"]["limit"] = 99
        for bad in (None, -1, False, "2"):
            self.assert_incomplete({**self.inputs, "limit": bad})
        result = c.evaluate(**{**self.inputs, "limit": 0})
        self.assertEqual(result["evaluation_status"], "Evaluated")
        self.assertNotIn("limit", result)

    def test_t09_no_prior_metrics_in_next_result(self):
        self.assertIn("aggregate_counts", c.run_batch("SYN-100", 2))
        self.inputs["candidate"] = self.inputs["baseline"]
        result = c.evaluate(**self.inputs)
        self.assertEqual(set(result), {"verification", "evaluation_status"})
        self.assertEqual(result["verification"]["status"], "Mismatch")


if __name__ == "__main__":
    unittest.main(verbosity=2)
