# Mustafa · Week 7 · Should the bank approve this update?

[Policy](policy.py) · [Run the tests](test_policy.py) · [Shared decision matrix](../README.md) · [Paul’s screen checks](../Paul/README.md) · [Existing Flask tests](../../../../tests/test_week7.py)

**Two misses can lead to two decisions.** Mobile wallet payments stayed at two misses, exactly the bank limit, with no increase in false alarms. **Approve** sends that update for human sign-off. Contactless payments rose from one miss to two. **Review** asks the bank to investigate the additional miss.

## Apply the first rule that fits

| Check | Decision | What the reviewer receives |
| --- | --- | --- |
| A version is missing or the reported name differs | **Block** | Request a corrected run. No counts. |
| Versions match but the comparison is incomplete | **Review** | Identify the missing or inconsistent evidence. No counts. |
| The update exceeds the bank’s missed-fraud limit | **Block** | Show the excess and request a corrected update. |
| Within the limit, misses or false alarms increased | **Review** | Identify each increase and investigate it. |
| Within the limit, neither count increased | **Approve** | Send for human sign-off. |

The [Week 6 comparison](../../Week-06/Mustafa/comparison.py) checks versions and evidence before counting. The bank supplies the limit. Zero is valid. A missing limit requires Review after verification passes. The vendor cannot replace it.

## Observed outcomes

Counts read **current → update**. Simulated verification compares names only. No recommendation deploys a model.

| Case | Misses | False alarms | Limit | Result |
| --- | --- | --- | --- | --- |
| T01 · Debit cards | 1 → 0 | 1 → 1 | 2 | Approve |
| T03 · Card payments | 1 → 4 | 0 → 0 | 2 | Block · two above the limit |
| T03 · Same predictions, higher bank limit | 1 → 4 | 0 → 0 | 4 | Review · three more misses |
| T05 · Mobile wallet | 2 → 2 | 1 → 1 | 2 | Approve |
| T10 · Contactless | 1 → 2 | 1 → 1 | 2 | Review · one more miss |
| T11 · Flag-all control | 2 → 0 | 1 → 3 | 1 | Review · two more false alarms |

T02 and T06 blocked before evaluation. T04, T07, T08a, T08b and S05a required Review without counts. T11 uses the agreed synthetic flag-all control. The other complete comparisons use the Week 5 models.

## Reproduce the checks

From the repository root with Python 3.12, run:

```powershell
python -B notes/Development/Week-07/Mustafa/test_policy.py
```

Seven standard-library tests passed against the 12 approved records and additional boundary cases. For two unchanged misses, limits of 1, 2 and 3 gave Block, Approve and Approve. Raising only false alarms triggered Review. Exceeding the limit took priority even when both error counts increased.

A separate check compared the decision labels from this module and the existing [Flask recommendation function](../../../../app.py) at revision 051bcf6. All 3,125 combinations of baseline and update misses, false alarms and limits from 0 through 4 agreed. This was a function-level comparison, not a browser run.

## Handoff

Call `decide(batch_id, bank_limit, requested, labels, baseline, candidate)` with the private Week 6 inputs. It returns verification, evaluation status, decision, reason and next action. Counts appear only for evaluated runs. The [Week 4 contract](../../Week-04/README.md) defines the remaining run metadata. The shared Flask route remains unchanged.

The standalone interpreter ran the focused tests. The Windows alias could not start `python -m pytest -q`, the standalone interpreter lacked pytest, and the OpenSpec CLI was unavailable for `openspec validate vendor-approval-workflow --strict`. Joint review with Paul remains pending.
