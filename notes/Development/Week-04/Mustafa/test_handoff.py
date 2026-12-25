"""Week 4 fixture acceptance checks. No Flask service or trained model is needed."""
import json
import unittest
from copy import deepcopy
from pathlib import Path
from runpy import run_path
from unittest.mock import Mock
from uuid import uuid4

HERE = Path(__file__).resolve().parent
WEEK2 = HERE.parents[1] / "Week-02"
fixtures = run_path(str(WEEK2 / "Mustafa/check_cases.py"))
reference = run_path(str(WEEK2 / "Paul/check_cases.py"))["evaluate_response"]
contract = run_path(str(HERE.parent / "Paul/check_contract.py"))
reports = {**contract["CASES"],
           **json.loads((HERE / "additional_reports.json").read_text(encoding="utf-8"))}

# Independent expectations from the signed-off case table. Pairs are baseline, requested.
EXPECTED = {
    "T01":  ("SYN-01",  "Approve", (1, 0), (1, 1)),
    "T02":  ("SYN-01",  "Block",   None,   None),
    "T03":  ("SYN-100", "Block",   (1, 4), (0, 0)),
    "T04":  ("SYN-01",  "Review",  None,   None),
    "T05":  ("SYN-05",  "Approve", (2, 2), (1, 1)),
    "T06":  ("SYN-01",  "Block",   None,   None),
    "T07":  ("SYN-01",  "Review",  None,   None),
    "T08a": ("SYN-01",  "Review",  None,   None),
    "T08b": ("SYN-01",  "Review",  None,   None),
    "T10":  ("SYN-10",  "Review",  (1, 2), (1, 1)),
    "T11":  ("M01",     "Review",  (2, 0), (1, 3)),
    "S05a": ("SYN-01",  "Review",  None,   None),
}


def scenario(name):
    batch = EXPECTED[name][0]
    labels, baseline, update = fixtures["inputs"](batch)
    version = "fraud-v2-all" if name == "T11" else "fraud-v2"
    bank = dict(expected=version, labels=labels, baseline=baseline,
                limit=1 if name == "T11" else 2)
    response = dict(version=version, rows=list(update.items()))
    if name == "T02":
        response.update(version="fraud-v1", rows=list(baseline.items()))
    elif name in ("T04", "T06"):
        bank["baseline"] = None
        if name == "T06":
            response["version"] = None
    elif name == "T07":
        response["rows"] = [("R999" if k == "R006" else k, v) for k, v in update.items()]
    elif name == "T08a":
        labels["R002"] = None
    elif name == "T08b":
        bank["limit"] = None
    elif name == "T11":
        response["rows"] = [(k, 1) for k in update]
    elif name == "S05a":
        response["rows"].append(response["rows"][0])
    return bank, response


def version_status(requested, reported):
    if any(not isinstance(v, str) or not v.strip() for v in (requested, reported)):
        return "Missing"
    return "Match" if requested == reported else "Mismatch"


def compare(bank, response, evaluator=reference):
    """Test adapter for the private inputs, including strict binary types before counting."""
    if version_status(bank["expected"], response.get("version")) != "Match":
        return "Block", None
    limit = bank["limit"]
    if type(limit) is not int or limit < 0:
        return "Review", None
    groups = [list((bank[key] or {}).items()) for key in ("labels", "baseline")]
    groups.append(response.get("rows") or [])
    for rows in groups:
        if not rows or any(not isinstance(k, str) or not k.strip()
                           or type(v) is not int or v not in (0, 1) for k, v in rows):
            return "Review", None
        ids = {k for k, _ in rows}
        if len(ids) != len(rows) or ids != bank["labels"].keys():
            return "Review", None
    return evaluator(bank, response)


def current(record, setup):
    return (all(record[k] == setup[k] for k in ("run_id", "batch_id", "bank_miss_limit"))
            and all(record["versions"][k] == setup["versions"][k]
                    for k in ("baseline", "requested")))


class Handoff(unittest.TestCase):
    def test_reports_against_fixed_predictions(self):
        self.assertEqual(set(reports), set(EXPECTED))
        self.assertEqual(len({r["run_id"] for r in reports.values()}), len(reports))
        for name, (batch, decision, misses, alarms) in EXPECTED.items():
            with self.subTest(case=name):
                bank, reply = scenario(name)
                row = reports[name]
                contract["Contract"]().check_record(row)
                self.assertEqual(row["batch_id"], batch)
                self.assertEqual(row["bank_miss_limit"], bank["limit"])
                self.assertEqual(row["versions"], dict(baseline="fraud-v1",
                                 requested=bank["expected"], reported=reply["version"]))
                self.assertEqual(row["verification"]["status"],
                                 version_status(bank["expected"], reply["version"]))
                self.assertEqual(row["decision"], decision)
                spy = Mock(wraps=reference)
                self.assertEqual(compare(bank, reply, spy), (decision, misses))
                if misses is None:
                    spy.assert_not_called()
                    self.assertEqual(row["evaluation_status"], "Not evaluated")
                    self.assertNotIn("aggregate_counts", row)
                    continue
                spy.assert_called_once()
                self.assertEqual(row["evaluation_status"], "Evaluated")
                for i, (key, predictions) in enumerate([
                        ("baseline", bank["baseline"]), ("requested", dict(reply["rows"]))]):
                    fraud = {k for k, label in bank["labels"].items() if label}
                    flagged = {k for k, flag in predictions.items() if flag}
                    counts = dict(misses=len(fraud - flagged), false_alarms=len(flagged - fraud))
                    self.assertEqual(counts, dict(misses=misses[i], false_alarms=alarms[i]))
                    self.assertEqual(row["aggregate_counts"][key], counts)

    def test_missing_versions_and_exact_match(self):
        for expected, reported in [(None, None), (" ", ""), ("", "fraud-v2"),
                                   ("fraud-v2", "   "), ("fraud-v2", "FRAUD-V2")]:
            bank, reply = scenario("T04")
            bank["expected"], reply["version"] = expected, reported
            spy = Mock()
            self.assertEqual(compare(bank, reply, spy), ("Block", None))
            spy.assert_not_called()

    def test_s05_bank_limit_and_precedence(self):
        for name, override, result in [("T03", 99, ("Block", (1, 4))),
                                       ("T05", 0, ("Approve", (2, 2))),
                                       ("T08b", 99, ("Review", None))]:
            bank, reply = scenario(name)
            reply["limit"] = override
            self.assertEqual(compare(bank, reply), result)
        bank, reply = scenario("T01")
        bank["limit"] = 0
        self.assertEqual(compare(bank, reply), ("Approve", (1, 0)))
        bank, reply = scenario("T03")
        reply["rows"].append(("R021", 1))
        self.assertEqual(compare(bank, reply), ("Review", None))  # Duplicate
        reply["rows"] = [("R021", 1) if k == "R021" else (k, v)
                         for k, v in reply["rows"][:-1]]
        self.assertEqual(compare(bank, reply), ("Block", (1, 4)))  # Both measures worse

    def test_row_order_and_invalid_predictions(self):
        bank, reply = scenario("T01")
        reply["rows"].reverse()
        self.assertEqual(compare(bank, reply), ("Approve", (1, 0)))
        for value in (None, True, 2, "1", 0.5):
            reply["rows"][0] = ("R006", value)
            self.assertEqual(compare(bank, reply), ("Review", None))
        reply["rows"].pop(0)
        self.assertEqual(compare(bank, reply), ("Review", None))
        bank, reply = scenario("T01")
        del bank["baseline"]["R001"]
        self.assertEqual(compare(bank, reply), ("Review", None))

    def test_t09_late_record_and_same_batch_rerun(self):
        active = reports["T02"]
        arrivals = [active, reports["T03"]]
        accepted = [row for row in arrivals if current(row, active)]
        self.assertEqual(accepted, [active])
        self.assertNotIn("aggregate_counts", accepted[0])
        for key, value in [("run_id", str(uuid4())), ("batch_id", "other"),
                           ("bank_miss_limit", 0)]:
            self.assertFalse(current({**active, key: value}, active))
        for field in ("baseline", "requested"):
            stale = deepcopy(active)
            stale["versions"][field] = "other"
            self.assertFalse(current(stale, active))

    def test_report_rejects_private_fields(self):
        for case in ("T02", "T04", "T03"):
            for key in ("rows", "predictions", "scores", "labels", "raw_error"):
                with self.subTest(case=case, key=key), self.assertRaises(AssertionError):
                    contract["Contract"]().check_record({**reports[case], key: "SYNTHETIC_MARKER"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
