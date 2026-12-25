"""Acceptance checks for the Week 5 private scoring module."""
import csv
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
from unittest.mock import patch

if __package__:
    from . import classifiers as model
else:
    import classifiers as model

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "Week-02" / "Mustafa" / "cases.csv"
BATCHES = {"M01": 6, "SYN-01": 6, "SYN-05": 6, "SYN-10": 6, "SYN-100": 100}
VERSIONS = ("fraud-v1", "fraud-v2")


def snapshot():
    result = []
    for batch in sorted(BATCHES):
        old, new = [{p.case_id: p.score for p in model.predict(batch, version)}
                    for version in VERSIONS]
        result.extend((batch, key, old[key], new[key]) for key in sorted(old))
    return json.dumps(result)


class ClassifierTests(unittest.TestCase):
    def test_all_inputs_and_flags_against_week_two(self):
        with REFERENCE.open(encoding="utf-8", newline="") as file:
            expected = list(csv.DictReader(file))
        self.assertEqual(len(expected), 124)
        with model.DATA.open(encoding="utf-8", newline="") as file:
            data = csv.DictReader(file)
            self.assertEqual(data.fieldnames, ["batch", "id", "channel", "amount_usd",
                             "new_device", "prior_payments_10m", "failed_logins_1h"])
            self.assertEqual(sum(1 for _ in data), 124)
        for batch, size in BATCHES.items():
            cases = model.load_batch(batch)
            rows = [r for r in expected if r["batch"] == batch]
            self.assertEqual(len(cases), size)
            self.assertEqual(set(cases), {r["id"] for r in rows})
            for r in rows:
                x = cases[r["id"]]
                self.assertEqual((x.channel, x.amount_usd, x.new_device),
                                 (r["channel"], int(r["amount_usd"]), int(r["new_device"])))
            for version, column in zip(VERSIONS, ("baseline", "update")):
                with self.subTest(batch=batch, version=version):
                    reply = model.model_response(batch, version)
                    self.assertEqual(set(reply), {"version", "rows"})
                    self.assertEqual(reply["version"], version)
                    self.assertEqual(len(reply["rows"]), size)
                    self.assertEqual(dict(reply["rows"]), {r["id"]: int(r[column]) for r in rows})
                    for p in model.predict(batch, version):
                        self.assertIs(type(p.score), int)
                        self.assertTrue(0 <= p.score <= 100)
                        self.assertIs(type(p.flag), int)
                        self.assertEqual(p.flag, int(p.score >= 50))

    def test_week_four_private_handoff(self):
        handoff = run_path(str(HERE.parents[1] / "Week-04/Mustafa/test_handoff.py"))
        for name in ("T01", "T03", "T05", "T10"):
            with self.subTest(case=name):
                batch, decision, misses, _ = handoff["EXPECTED"][name]
                bank, _ = handoff["scenario"](name)
                baseline = model.model_response(batch, "fraud-v1")
                bank["baseline"] = dict(baseline["rows"])
                update = model.model_response(batch, "fraud-v2")
                self.assertEqual(handoff["compare"](bank, update), (decision, misses))

    def test_repeat_and_fresh_interpreter(self):
        first = snapshot()
        self.assertEqual(first, snapshot())
        fresh = subprocess.check_output(
            [sys.executable, "-B", "-c", "from test_classifiers import snapshot; print(snapshot())"],
            cwd=HERE, text=True)
        self.assertEqual(first, fresh.strip())
        # Lock every score, including changes too small to flip a flag.
        self.assertEqual(hashlib.sha256(first.encode()).hexdigest(),
                         "77d7be2ec1d6b39fa902b173152c1e7a59d32a2a4fd0af5bdfa5a53c160f4274")

    def test_hand_calculation_and_boundary(self):
        a = model.load_batch("M01")["A1"]
        b = model.load_batch("M01")["B2"]
        self.assertEqual((model.score_v1(a), model.score_v2(a)), (35, 60))
        self.assertEqual((model.score_v1(b), model.score_v2(b)), (60, 35))
        for score, expected in [(49, 0), (50, 1), (51, 1)]:
            self.assertEqual(model.Prediction("sample", score).flag, expected)
        for score in (model.score_v1, model.score_v2):
            self.assertEqual(score(model.Features("transfer", 10, 0, 0, 0)), 0)
            self.assertEqual(score(model.Features("transfer", 10, 0, 30, 20)), 100)

    def test_order_does_not_change_scores_and_duplicates_fail(self):
        lines = model.DATA.read_text(encoding="utf-8").splitlines()
        before = snapshot()
        with TemporaryDirectory() as folder:
            path = Path(folder) / "test.csv"
            with patch.object(model, "DATA", path):
                path.write_text("\n".join([lines[0], *reversed(lines[1:])]), encoding="utf-8")
                self.assertEqual(snapshot(), before)
                path.write_text("\n".join(lines + [lines[1]]), encoding="utf-8")
                with self.assertRaises(ValueError):
                    model.load_batch("SYN-01")

    def test_unknown_names_and_invalid_features(self):
        with self.assertRaises(ValueError):
            model.predict("missing", "fraud-v1")
        for version in (None, "FRAUD-V2", "fraud-v2-all", "fraud-v3"):
            with self.assertRaises(ValueError):
                model.predict("M01", version)
        for invalid in (-1, True, "2", 0.5):
            with self.assertRaises(ValueError):
                model.Features("transfer", 100, 1, invalid, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
