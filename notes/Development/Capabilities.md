# Weeks 6–12 · What must work

[All weeks](README.md) · [Field agreement](Week-04/README.md) · [Current architecture](https://github.com/PaulMosincat/vendor-model-approval/blob/main/notes/Architecture/README.md)

A week closes when the team can repeat the check, link the result and record joint approval. A passing example alone does not establish a working capability. Keep a failed check visible until it is resolved.

## Week 6 · Live scoring and simulated verification

**Implementation tested · joint approval pending.** [Paul’s integration evidence](Week-06/Paul/README.md) · [Mustafa’s comparisons](Week-06/Mustafa/README.md)

- Paul must demonstrate that a changed synthetic input changes the HTTP result without editing expected answers. A failed version must call neither the performance comparison nor the recommendation function.
- Mustafa must reproduce both models’ totals on matching batches and reject missing, duplicate or substituted IDs.
- Together run Card payments then Online transfers · domestic. Expect one versus four misses first, then a version block with no counts in the response or page. Do not claim cryptographic identity.

## Week 7 · Dynamic recommendations

**Initial logic implemented · review pending.** [Assignments](Week-07/README.md)

- Mustafa checks the same predictions against bank limits of two and four. Four misses versus one should move from Block to Review. A vendor override cannot change the limit.
- Paul shows the version status, decision, reason and next action separately. Missing evidence means Review without counts. Missing version takes precedence and means Block.
- Both confirm T01 and T05 approve, T03 blocks, T10 and the T11 flag-all control require review. A rise in false alarms alone must trigger review. Save the decision matrix and UI evidence.

## Week 8 · Connected local MVP

**Open.** [Assignments](Week-08/README.md)

- Paul documents one launch command after setup. Change a selection mid-run, delay the older response and simulate a failure. Old data must never replace the current review.
- Mustafa compares browser results with independent hand counts. Exercise approval, both kinds of block and manual review. Confirm expected-answer fields are unnecessary for scoring.
- Both repeat the walkthrough on their own machines. Attach launch steps, commands and observed results. Record integration failures separately from optional dependency failures.

## Week 9 · Reports

**Open.** [Assignments](Week-09/README.md)

- Paul provides a keyboard-accessible export that only uses the active completed run. Mustafa checks the report against the rendered decision and the Week 4 field agreement.
- Compare a successful run and both block paths. Confirm identical IDs, versions, method, outcome, bank limit, reason and next action. Skipped comparisons omit counts. Inspect the actual files for raw rows, labels and scores.
- Save sanitized examples. Decide separately whether reopening a review after restart is needed. A database is optional for export.

## Week 10 · Accessibility

**Open.** [Assignments](Week-10/README.md)

- Paul checks all outcomes with keyboard only, visible focus, contrast, 200% text size and 320 CSS pixel reflow. Mustafa records the screen reader and browser used, what was announced and where focus landed.
- Verify that a reviewer can hear the decision and reason, recover from an error and export without a mouse. Record each failure with an owner and retest. Automated scans alone do not establish conformance.

## Week 11 · Research reproduction

**Open.** [Assignments](Week-11/README.md)

- Paul attempts the smallest supported upstream encrypted-inference example in an isolated branch with public or synthetic data. Mustafa records the source revision, dependencies, machine, commands and observed output.
- Deliver a repeatable run or a specific reproducible blocker. Document which inputs and keys stay with the client. Image benchmarks do not establish fraud-model performance.

## Week 12 · Proof feasibility decision

**Open.** [Assignments](Week-12/README.md)

- If the example runs, Paul checks that the supported verifier accepts the correct model, batch and result together and rejects inconsistent combinations before decryption. Record inference, proving, verification and peak memory separately.
- Mustafa checks the evidence and report wording. Jointly record whether to integrate, defer or stop, with reasons and unresolved risks. A documented deferral completes the assessment but does not establish a working proof. Keep Simulated verification visible unless integration is demonstrated.

## Evidence to record in each weekly README

- Revision, owner and environment
- Command or reviewer steps, expected result and observed result
- Link to test output or sanitized artifact
- Remaining gap, next owner and joint approval
