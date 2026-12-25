# Mustafa · Week 4 · From predictions to a decision report

[Paul’s response fields](../Paul/README.md) · [Fixed transactions](../../Week-02/Mustafa/cases.csv) · [Acceptance tests](test_handoff.py) · [Additional reports](additional_reports.json)

**Scoring and reporting review.** I can use Paul’s field names for both the baseline and the update. The screen, print view and JSON download can use the same finished record. The bank keeps individual predictions and labels on the server. The reviewer receives totals only when the comparison is complete.

For example, T05 and T10 both end at the bank’s limit of two misses. In T05 the baseline also missed two, so the update earns **Approve**. In T10 the baseline missed only one, so the update needs **Review**. This is why the report needs both counts, even when the bank’s limit is already visible.

## 1 · Inputs the bank compares

The [Week 2 CSV](../../Week-02/Mustafa/README.md) supplies expected answers for testing. Each comparison uses one batch. Select the batch first, then match transactions by ID even if the vendor returns them in a different order.

| Source | Private field | Required meaning |
| --- | --- | --- |
| Bank | `batch`, `id` | Nonblank strings. Each ID occurs once within the selected batch. Check for duplicates before converting rows to a lookup table. |
| Bank | `label` | Integer 1 for fraud or 0 for legitimate. The classifier never receives the answer. |
| Current model | `baseline` | One prediction per ID from `fraud-v1`. A known version name alone cannot supply missing predictions. |
| Proposed model | `update` | One prediction per ID from the reported model. Both models use integer 1 for Flag and 0 for Clear. Reject missing values, booleans, strings and probabilities as categorical answers. |
| Bank | `expected`, `limit` | Requested version and maximum missed fraud count. Use the bank’s nonnegative integer, including zero. Ignore any limit in the vendor response. |
| Vendor response | `version`, `rows` | Reported version and a list of ID/prediction pairs for this batch. Preserve the list until uniqueness is checked. |

The private names above follow the [Week 2 reference](../../Week-02/Paul/check_cases.py). For example, a single prediction is `["R002", 0]`. The bank joins it to the label and baseline using R002. An absent prediction is never a zero. A whole missing baseline or a single missing row prevents comparison.

## 2 · Rules for counting and stopping

1. **Verify first.** Normalize absent or blank version names to `null`. If either name is missing or the names differ, **Block** before counting. Compare nonblank names exactly.
2. **Check the evidence.** After a match, require complete binary labels and predictions on identical case IDs, plus a valid bank limit. If anything is missing or inconsistent, return **Review** without counts.
3. **Count each model separately.** A fraud label of 1 with a prediction of 0 adds one miss. A legitimate label of 0 with a prediction of 1 adds one false alarm.
4. **Decide in order.** Block above the limit. Otherwise, Review if either count increased from the baseline. Approve if neither increased.

## 3 · Fields shared by the screen and report

Use [Paul’s ten records](../Paul/examples.json) and [two additional records](additional_reports.json) as examples. The outer case names are test labels. Export one record per run.

| Finished field | Agreement for scoring and reporting |
| --- | --- |
| `synthetic`, `review` | Boolean `true` and a nonempty review name. |
| `run_id`, `batch_id` | Echo the fresh UUID for the active request and the selected batch ID. The same batch can be rerun under a new UUID. |
| `versions.baseline`, `versions.requested`, `versions.reported` | Current, requested and returned names respectively. Keep the baseline name even when predictions are missing. Display a null requested or reported name as Missing. |
| `verification.mode`, `verification.status` | Always **Simulated verification**. Display `Match` as Passed and `Mismatch` or `Missing` as Failed. A matching name cannot prove execution. |
| `bank_miss_limit` | Bank setting or `null` if unavailable. Keep this setting even when evaluation stops. |
| `evaluation_status` | Exactly `Evaluated` or `Not evaluated`. |
| `aggregate_counts.baseline`, `aggregate_counts.requested` | Each contains nonnegative integer `misses` and `false_alarms`. Map CSV `update` to `requested`. Omit the entire `aggregate_counts` key when skipped. |
| `decision`, `reason`, `next_action` | Approve, Block or Review, followed by a plain explanation and a concrete next step. Use controlled text. Keep raw errors, scores, labels and transaction rows out of all three views. |

**T10 by hand.** Both models miss R001. Only the update misses R002. Both falsely flag R004. The resulting section of the report is:

```json
{
  "aggregate_counts": {
    "baseline":  { "misses": 1, "false_alarms": 1 },
    "requested": { "misses": 2, "false_alarms": 1 }
  }
}
```

## 4 · Acceptance cases

Unless specified, request and receive `fraud-v2` with a bank limit of 2. Counts read **baseline → requested**. A dash means the counts key must be absent. Skipped cases use SYN-01 unless otherwise stated.

| Case | Input or change | Misses | False alarms | Expected result |
| --- | --- | --- | --- | --- |
| T01 | SYN-01 | 1 → 0 | 1 → 1 | **Approve** · Fewer misses |
| T02 | Receive fraud-v1 | — | — | **Block** · Version mismatch |
| T03 | SYN-100 | 1 → 4 | 0 → 0 | **Block** · Two above the bank limit |
| T04 | Remove baseline predictions | — | — | **Review** · Obtain baseline |
| T05 | SYN-05 | 2 → 2 | 1 → 1 | **Approve** · At limit, neither count increased |
| T06 | Remove reported version and baseline | — | — | **Block** · Missing version takes priority |
| T07 | Replace R006 with R999 in the update | — | — | **Review** · Different IDs despite equal batch sizes |
| T08a | Remove the R002 label | — | — | **Review** · Missing label |
| T08b | Remove the bank limit | — | — | **Review** · Missing limit |
| T09 | Select T03, then T02. Deliver T03 last. | — | — | **Block** · Only the current T02 report is eligible |
| T10 | SYN-10 | 1 → 2 | 1 → 1 | **Review** · Misses increased at the limit |
| T11 | M01, request and receive fraud-v2-all, limit 1 | 2 → 0 | 1 → 3 | **Review** · Every legitimate case flagged |
| S05a | Repeat an ID before indexing | — | — | **Review** · Duplicate ID |
| S05b | Vendor suggests 99 for T03 or 0 for T05 | As above | As above | **Block** T03 and **Approve** T05 using the bank’s limit of 2 |

**T09 is a sequence, not a new report format.** Clear the previous result and disable export on selection or rerun. Accept a response only for the active run ID, batch, baseline, requested version and bank limit. A timeout or contradictory response needs a retry message with no decision or export.

## 5 · Verification record

From the repository root, run the following with Python 3. No external packages are needed for these checks.

```text
python -B notes/Development/Week-04/Mustafa/test_handoff.py
python -B notes/Development/Week-04/Paul/check_contract.py
python -B notes/Development/Week-02/Mustafa/check_cases.py
python -B notes/Development/Week-02/Paul/check_cases.py
```

**Result against development revision 9430a89** · All 18 test methods passed with standalone Python 3.12.14 (6 + 4 + 3 + 5). The new checks compare 12 records with the fixed cases, independently recount both metrics, test withheld fields and simulate late responses. The repository-wide command `python -m pytest -q` could not start through the Windows alias. The standalone interpreter did not have pytest.

**Still open** · The checks exercise test data and a reference adapter. Confirm evaluator calls, actual response and download contents, browser resets and logs in the Flask app. Joint sign-off belongs in the [shared handoff](../README.md) after review. The proposed T07 and T08a wording is ready for Paul to review.
