"""Server-side comparison of two model responses for one synthetic bank batch."""
import csv
import json
from pathlib import Path
from runpy import run_path

WEEKS = Path(__file__).resolve().parents[2]
LABEL_FILE = WEEKS / "Week-02/Mustafa/cases.csv"
# Weekly folder names contain hyphens. Load only the project's local scoring module.
models = run_path(str(WEEKS / "Week-05/Mustafa/classifiers.py"))
BASELINE = models["BASELINE"]
UPDATE = models["UPDATE"]


class IncompleteEvidence(ValueError):
    """A controlled reason for withholding the entire comparison."""


def bank_labels(batch_id):
    """Read only case IDs and ground truth, never the saved prediction columns."""
    labels = []
    with LABEL_FILE.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            if row["batch"] == batch_id:
                value = row["label"]
                labels.append((row["id"], int(value) if value in ("0", "1") else None))
    return {"batch_id": batch_id, "rows": labels}


def model_batch(batch_id, version):
    """Keep batch provenance alongside the private Week 5 response."""
    return {"batch_id": batch_id, **models["model_response"](batch_id, version)}


def index_rows(rows, source):
    if not isinstance(rows, (list, tuple)) or not rows:
        raise IncompleteEvidence(f"Missing {source}.")
    indexed = {}
    for pair in rows:
        if not isinstance(pair, (tuple, list)) or len(pair) != 2:
            raise IncompleteEvidence(f"Invalid {source} row.")
        key, value = pair
        if not isinstance(key, str) or not key.strip() or key in indexed:
            raise IncompleteEvidence(f"Missing or duplicate ID in {source}.")
        if type(value) is not int or value not in (0, 1):
            raise IncompleteEvidence(f"Missing or invalid value in {source}.")
        indexed[key] = value
    return indexed


def count_errors(labels, predictions):
    misses = false_alarms = 0
    for key, truth in labels.items():
        flag = predictions[key]
        if truth == 1 and flag == 0:
            misses += 1
        elif truth == 0 and flag == 1:
            false_alarms += 1
    return {"misses": misses, "false_alarms": false_alarms}


def compare_verified(batch_id, limit, labels, baseline, candidate):
    """Call only after a version match. Validate every input before counting either model."""
    if type(limit) is not int or limit < 0:
        raise IncompleteEvidence("Missing or invalid bank limit.")
    if not isinstance(batch_id, str) or not batch_id.strip():
        raise IncompleteEvidence("Missing bank batch.")
    if not isinstance(baseline, dict) or baseline.get("version") != BASELINE:
        raise IncompleteEvidence("Missing or incorrect baseline.")
    if not isinstance(candidate, dict):
        raise IncompleteEvidence("Missing candidate.")
    if not isinstance(labels, dict):
        raise IncompleteEvidence("Missing bank labels.")
    if any(r.get("batch_id") != batch_id for r in (labels, baseline, candidate)):
        raise IncompleteEvidence("Batch references do not match.")
    truth = index_rows(labels.get("rows"), "bank labels")
    old = index_rows(baseline.get("rows"), "baseline predictions")
    new = index_rows(candidate.get("rows"), "candidate predictions")
    if truth.keys() != old.keys() or truth.keys() != new.keys():
        raise IncompleteEvidence("Transaction IDs do not match.")
    # A common omission across all three inputs would otherwise look complete.
    try:
        roster = models["load_batch"](batch_id)
    except ValueError as error:
        raise IncompleteEvidence("Invalid bank batch.") from error
    if truth.keys() != roster.keys():
        raise IncompleteEvidence("The comparison does not cover the selected batch.")
    return {"baseline": count_errors(truth, old), "requested": count_errors(truth, new)}


def evaluate(batch_id, limit, requested, labels, baseline, candidate):
    """Guard the comparison for standalone checks. Return a partial record, never raw rows."""
    reported = candidate.get("version") if isinstance(candidate, dict) else None
    if any(not isinstance(v, str) or not v.strip() for v in (requested, reported)):
        status = "Missing"
    else:
        status = "Match" if requested == reported else "Mismatch"
    result = {"verification": {"mode": "Simulated verification", "status": status},
              "evaluation_status": "Not evaluated"}
    if status != "Match":
        return result
    try:
        counts = compare_verified(batch_id, limit, labels, baseline, candidate)
    except IncompleteEvidence as error:
        return {**result, "reason": str(error)}
    return {**result, "evaluation_status": "Evaluated", "aggregate_counts": counts}


def run_batch(batch_id, limit):
    """Score both real Week 5 versions with one bank-selected batch."""
    return evaluate(batch_id, limit, UPDATE, bank_labels(batch_id),
                    model_batch(batch_id, BASELINE), model_batch(batch_id, UPDATE))


if __name__ == "__main__":
    for batch in ("SYN-01", "SYN-100", "SYN-05", "SYN-10", "M01"):
        print(batch, json.dumps(run_batch(batch, 1 if batch == "M01" else 2)))
