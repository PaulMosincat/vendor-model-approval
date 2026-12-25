# Week 4 · What can the bank reviewer see?

**Month 1 complete.** Paul confirmed that he and Mustafa agree on the field names, decision rules and acceptance examples. Both can start [Month 2 · Week 5](../Week-05/README.md) independently. This closes the design handoff. The running application still needs to enforce these rules.

[Paul’s UI contract](Paul/README.md) · [Mustafa’s scoring rules](Mustafa/README.md) · [Week 3 design](../Week-03/README.md) · [OpenSpec proposal](../../../openspec/changes/vendor-approval-workflow/proposal.md)

## The decision we made

**One run produces one record for the screen, print view and JSON download.** Mustafa’s side checks the evidence and counts mistakes. Paul’s side shows the recommendation, reason and next action. The bank keeps the individual transactions, labels, predictions and scores on the server. A reviewer can recommend a release, but the tool never deploys it.

Consider two blocked updates. In T02 the vendor reports the wrong version. The reviewer asks for the requested version and sees no performance figures. In T03 the version matches but the update misses four fraud cases against a limit of two. The reviewer sees the comparison and asks the vendor to fix the model. The decision is identical. The evidence and next action are different.

## From a selection to a report

1. **Paul · Start the review.** Show the synthetic batch, current model, requested model and bank limit. Generate a fresh run UUID even for a rerun. Clear the previous report and disable export.
2. **Check the version first.** A blank or absent version becomes null. Compare nonblank names exactly. Label this **Simulated verification**. A matching name cannot prove which model ran.
3. **Mustafa · Check the batch.** Match by transaction ID within the selected batch, regardless of row order. Require unique and identical IDs, binary labels and predictions for both models, and a bank limit. Zero is valid. Ignore any vendor limit.
4. **Count only complete comparisons.** A fraud case cleared by a model is a miss. A legitimate transaction flagged by a model is a false alarm. Count each separately for both models.
5. **Paul · Show the current record.** Match the run UUID and selected setup before rendering. Ignore late responses. A timeout or malformed response leaves no decision or export. Offer a retry.

## Decision order

Use the first applicable row. Every finished report retains the reason and next action.

| Condition | Recommendation | Performance shown | Reviewer action |
| --- | --- | --- | --- |
| Wrong or missing version | Block | Not evaluated | Request a corrected run |
| Version matches but evidence is incomplete | Review | Not evaluated | Repair the missing or inconsistent evidence |
| Update misses more than the bank permits | Block | Both models | Request an improved update |
| Within the limit but either count increases | Review | Both models | Investigate the regression |
| Within the limit and neither count increases | Approve | Both models | Send for human sign-off |

**At the boundary** · T05 and T10 both end at two misses. T05 starts at two and earns approval. T10 starts at one and needs review. T11 catches all fraud but raises false alarms from one to three, so it also needs review.

## Fields both sides will use

| What the reviewer needs | JSON fields and agreement |
| --- | --- |
| Which run? | `synthetic` is true. `review` is the display name. `run_id` identifies the request and `batch_id` identifies the data. |
| Which model? | `versions.baseline`, `versions.requested`, `versions.reported`. A known baseline name does not guarantee predictions exist. |
| Did the names match? | `verification.mode` is Simulated verification. `verification.status` is Match, Mismatch or Missing. Only Match displays Passed. |
| Was performance measured? | `bank_miss_limit` is the bank setting or null. `evaluation_status` is Evaluated or Not evaluated. |
| What changed? | Only if evaluated, `aggregate_counts.baseline` and `aggregate_counts.requested` each contain `misses` and `false_alarms`. Map CSV update to requested. If skipped, omit the whole counts key, even from hidden HTML. |
| What happens next? | `decision`, `reason`, `next_action`. Use controlled messages without raw errors or individual data. |

## Evidence and acceptance checks

[Paul’s 10 reports](Paul/examples.json) and [Mustafa’s 2 reports](Mustafa/additional_reports.json) form one example set. Keep their test IDs outside the exported record. T07 asks for aligned IDs and T08a asks for a restored label. Both require Review without counts. T09 tests a switch or rerun, so it needs no separate report.

From the repository root, run the following together.

```powershell
python -m pytest -q notes/Development/Week-04/Paul/check_contract.py notes/Development/Week-04/Mustafa/test_handoff.py
```

**Verified** · 10 Week 4 tests passed. The eight Week 2 reference tests also passed. These checks cover example records and simulated responses. See the [test handoff](../../Handoff.md) for the separate repository-wide test blocker.

**Still to verify in Flask** · A version failure must call the evaluator zero times. Inspect the actual response, HTML, printout, JSON and logs for private fields. Deliver an old response after a new selection. Check keyboard focus and screen-reader announcements. These checks remain open.

## Week 5 starting point

- [Paul](../Week-05/Paul/README.md) builds a local Flask page with accessible selection controls. Use the example records while scoring is in progress.
- [Mustafa](../Week-05/Mustafa/README.md) builds two versioned classifiers using synthetic records. Test repeatability independently of the UI.
- **Finish Week 5 together** when the page opens locally and a test proves the same model and inputs reproduce the same scores.
