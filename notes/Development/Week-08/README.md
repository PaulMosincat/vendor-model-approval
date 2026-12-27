# Week 8 · From a comparison to a saved review

**Working locally · Security review and joint approval pending** · [Week 7 decisions](../Week-07/README.md) · [All weeks](../README.md) · [Tools and setup](../../Tools.md#run-merrowgate)

Week 7 answered “Should the bank accept this update?” Week 8 lets a reviewer reopen the answer after closing the browser or restarting the app. Each comparison creates a separate saved record on that computer.

## What changed on screen

| Page | What to do |
| --- | --- |
| About | Start here when showing someone the problem. Open the Card payments example without running it. |
| Dashboard | Start a review or open the latest result. Counts represent saved runs. Running one case twice adds two records. |
| Vendor review | Choose one of 12 synthetic cases. Compare the current model with the update. Expand the field guide or bank policy for help. |
| History | Filter by recommendation and reopen a timestamped result. Opening a record leaves the original decision unchanged. |

The bridge explains **simulated verification**. A connected bridge means the version names match. A broken bridge means the check failed and the app withheld performance figures. Always read the recommendation separately.

## Five-minute walkthrough for Mustafa

1. Follow the [local setup](../../Tools.md#run-merrowgate). Start on **About**.
2. Run each case below. Compare the screen with the expected result. Save the run IDs for the restart check.

| Case | Expected result | Evidence |
| --- | --- | --- |
| Card payments | Block | Matching version, four misses against a limit of two |
| Online transfers · domestic | Block | Wrong version, no performance figures |
| Wire transfers | Review | Missing comparison baseline, no figures |
| Mobile wallet payments | Approve | Two misses in both models, no increase in false alarms |

3. Stop Flask with Ctrl+C, start it again using the same database and open **History**. Verify all four IDs, reasons and recommendations. Confirm opening a result leaves the total unchanged.
4. Record differences, test commands and the review link in [Handoff](../../Handoff.md).

## Who owns what

**[Paul · Application](Paul/README.md)** connected the dashboard, comparison screen and history. Switching cases clears the old result. A delayed response cannot replace the current view. A failed save must never appear successful.

**[Mustafa · Security](Mustafa/README.md)** traces the browser request to Flask and SQLite. Verify the server controls the limit, inspect a disposable database for raw records and check that version failures have no metrics row. Draft permissions for submitter, reviewer and administrator before Week 9.

## Tools and limits

Flask runs the rules. [SQLite storage](../../../history.py) saves a summary, run ID, time, versions, decision, reason and next action. Evaluated runs also save aggregate counts. Each partner has a separate local database. Git shares code and Markdown notes. It does not sync review history. Keep synthetic data on localhost until access controls are implemented.

~~~powershell
python -m pytest -q tests/test_history.py
~~~

[Storage tests](../../../tests/test_history.py) · [Browser checks](../../../tests/review.cjs) · [OpenSpec proposal](../../../openspec/changes/local-review-history/proposal.md) · [Development tools](../../Tools.md#development-tools-for-weeks-7-and-8)

- [ ] Paul confirms keyboard operation and failure handling.
- [ ] Mustafa records the storage checks and proposed access rules.
- [ ] Both link approval after comparing results.
