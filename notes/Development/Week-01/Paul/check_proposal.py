"""Reference checks for Week 1. No application or model is invoked."""
from pathlib import Path
import re
import unittest

HERE = Path(__file__).resolve().parent


def decide(expected, reported, labels, baseline, update, limit):
    if not expected or expected != reported:
        return "Block", None
    if (not labels or not baseline or not update or limit is None
            or labels.keys() != baseline.keys() or labels.keys() != update.keys()
            or any(v not in (0, 1) for data in (labels, baseline, update)
                   for v in data.values())):
        return "Review", None
    counts = tuple(sum(labels[k] == 1 and model[k] == 0 for k in labels)
                   for model in (baseline, update))
    if counts[1] > limit:
        return "Block", counts
    alarms = tuple(sum(labels[k] == 0 and model[k] == 1 for k in labels)
                   for model in (baseline, update))
    if counts[1] > counts[0] or alarms[1] > alarms[0]:
        return "Review", counts
    return "Approve", counts


class ProposalChecks(unittest.TestCase):
    def test_m01_and_flag_everything(self):
        text = (HERE.parent / "Mustafa" / "Fraud rules.md").read_text(encoding="utf8")
        rows = [[c.strip() for c in line.strip("|").split("|")]
                for line in text.splitlines() if re.match(r"^\| [ABC][12] \|", line)]
        self.assertEqual(len(rows), 6)
        labels = {r[0]: int(r[2]) for r in rows}
        self.assertEqual(set(labels), {"A1","A2","B1","B2","C1","C2"})
        models = [{r[0]: {"Clear": 0, "Flag": 1}[r[i]] for r in rows}
                  for i in (3, 4)]
        self.assertEqual(decide("v2", "v2", labels, *models, 1), ("Approve", (2, 1)))
        alarms = [{k for k in labels if not labels[k] and m[k]}
                  for m in models + [dict.fromkeys(labels, 1)]]
        self.assertEqual(alarms, [{"B2"}, {"A2"}, {"A2","B2","C2"}])
        self.assertEqual(decide("v2", "v2", labels, models[0], dict.fromkeys(labels, 1), 1),
                         ("Review", (2, 0)))

    def test_complete_batches(self):
        for name, old, new, outcome in [
            ("T01",1,0,"Approve"), ("T03",1,4,"Block"),
            ("T05",2,2,"Approve"), ("T10",1,2,"Review")]:
            with self.subTest(case=name):
                labels = {i: int(i < 20) for i in range(100)}
                a, b = [{i: int(n <= i < 20) for i in labels} for n in (old,new)]
                self.assertEqual(decide("v2","v2",labels,a,b,2), (outcome,(old,new)))
                if name == "T03":
                    self.assertEqual([sum(m.values()) / sum(labels.values()) for m in (a,b)],
                                     [0.95,0.80])

    def test_t11_false_alarms_and_block_priority(self):
        labels = {"fraud": 1, "legit": 0}
        baseline = labels.copy()
        flagged = {"fraud": 1, "legit": 1}
        self.assertEqual(decide("v2", "v2", labels, baseline, flagged, 0),
                         ("Review", (0, 0)))
        worse = {"fraud": 0, "legit": 1}
        self.assertEqual(decide("v2", "v2", labels, baseline, worse, 0),
                         ("Block", (0, 1)))
        self.assertEqual(decide("v2", "v2", labels, baseline, worse, 2),
                         ("Review", (0, 1)))

    def test_stop_conditions(self):
        data = {"x": 1}
        for name, version, labels, base, update, limit, result in [
            ("T02","v1",data,data,data,2,"Block"),
            ("T04","v2",data,None,data,2,"Review"),
            ("T06",None,data,None,data,2,"Block"),
            ("T07","v2",data,data,{"y":1},2,"Review"),
            ("T08 label","v2",{"x":None},data,data,2,"Review"),
            ("T08 limit","v2",data,data,data,None,"Review"),
            ("missing prediction","v2",data,data,{"x":None},2,"Review")]:
            with self.subTest(case=name):
                self.assertEqual(decide("v2",version,labels,base,update,limit), (result,None))


if __name__ == "__main__":
    unittest.main(verbosity=2)
