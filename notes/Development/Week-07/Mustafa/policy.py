"""Week 7 server-side recommendation. No Flask, storage, or deployment side effects."""
from pathlib import Path
from runpy import run_path

scoring = run_path(str(Path(__file__).resolve().parents[2] / "Week-06/Mustafa/comparison.py"))


def _recommend(counts, limit):
    """Use only complete counts produced by Week 6 and the bank's own limit."""
    old, new = counts["baseline"], counts["requested"]
    misses = new["misses"]
    if misses > limit:
        excess = misses - limit
        unit = "case" if misses == 1 else "cases"
        return ("Block", f"The update missed {misses} {unit}, {excess} above the bank limit of {limit}.",
                "Request a corrected update.")

    increases = []
    for field, title in (("misses", "Misses"), ("false_alarms", "False alarms")):
        if new[field] > old[field]:
            increases.append(f"{title} increased from {old[field]} to {new[field]}.")
    if increases:
        return "Review", " ".join(increases), "Investigate the regression before release."

    if misses < old["misses"]:
        reason = f"Misses fell from {old['misses']} to {misses} without more false alarms."
    elif misses == limit and old == new:
        reason = f"Misses stayed at the limit of {limit} and false alarms were unchanged."
    else:
        reason = "Within the bank limit. Neither count increased."
    return "Approve", reason, "Send for human sign-off."


def decide(batch_id, bank_limit, requested, labels, baseline, candidate):
    """Return the decision portion of the Week 4 record, with counts only if evaluated."""
    result = scoring["evaluate"](batch_id, bank_limit, requested, labels, baseline, candidate)
    status = result["verification"]["status"]
    if status != "Match":
        decision = "Block"
        reason = ("A required model version is missing." if status == "Missing"
                  else "The reported version differs from the requested version.")
        action = "Request a corrected run with the requested version."
    elif result["evaluation_status"] == "Not evaluated":
        decision = "Review"
        reason = result["reason"]
        action = "Correct the missing or inconsistent evidence and rerun."
        if baseline is None:
            reason = "Baseline results are missing."
            action = "Obtain the current model’s predictions for this batch and rerun."
    else:
        decision, reason, action = _recommend(result["aggregate_counts"], bank_limit)
    return {**result, "decision": decision, "reason": reason, "next_action": action}
