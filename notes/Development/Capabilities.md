# Weeks 6–20 · What must work

[Cybersecurity stack · Weeks 9–20](../Security/README.md)

[All weeks](README.md) · [Field agreement](Week-04/README.md) · [Current architecture](https://github.com/PaulMosincat/vendor-model-approval/blob/main/notes/Architecture/README.md)

A week closes when the team can repeat the check, link the result and record joint approval. A passing example alone does not establish a working capability. Keep a failed check visible until it is resolved.

## Week 6 · Live scoring and simulated verification

**Implementation tested · joint approval pending.** [Paul’s integration evidence](Week-06/Paul/README.md) · [Mustafa’s comparisons](Week-06/Mustafa/README.md)

- Paul must demonstrate that a changed synthetic input changes the HTTP result without editing expected answers. A failed version must call neither the performance comparison nor the recommendation function.
- Mustafa must reproduce both models’ totals on matching batches and reject missing, duplicate or substituted IDs.
- Together run Card payments then Online transfers · domestic. Expect one versus four misses first, then a version block with no counts in the response or page. Do not claim cryptographic identity.

## Week 7 · Dynamic recommendations

**Implementation tested · review pending.** [Assignments](Week-07/README.md)

- Mustafa checks the same predictions against bank limits of two and four. Four misses versus one should move from Block to Review. A vendor override cannot change the limit.
- Paul shows the version status, decision, reason and next action separately. Missing evidence means Review without counts. Missing version takes precedence and means Block.
- Both confirm T01 and T05 approve, T03 blocks, T10 and the T11 flag-all control require review. A rise in false alarms alone must trigger review. Save the decision matrix and UI evidence.

## Week 8 · Connected workspace

[Assignments](Week-08/README.md) · Restart Flask. Reopen Approve, Review and both Block paths. Version failures have no metrics. A failed request clears stale data.

## Week 9 · Accounts and 2FA

[Assignments](Week-09/README.md) · A correct password alone cannot open a protected page. Reject invalid codes and a reused recovery code. Logout ends access.

## Week 10 · Vendor and model registry

[Assignments](Week-10/README.md) · Register two versions. Archive one without losing old reviews. A viewer cannot edit through the UI or API.

## Week 11 · Approval center

[Assignments](Week-11/README.md) · A submitter cannot approve their own update. A policy change applies only to future runs. Reproduce an escalation.

## Week 12 · Analytics and reports

[Assignments](Week-12/README.md) · Dashboard totals match filtered records. A blocked report omits scores. Restore a backup and compare run IDs.

## Week 13 · Platform integration

[Assignments](Week-13/README.md) · Two test users complete a full review with no manual database edits. Document accessible operation and denied paths.

## Week 14 · Deployment rehearsal

[Assignments](Week-14/README.md) · Install on a clean machine, restore history and rehearse rollback. Keep the service local if deployment checks fail.

## Week 15 · User acceptance

[Assignments](Week-15/README.md) · A second reviewer can explain why a matching update was blocked and retrieve its history. Retest each fix.

## Week 16 · Platform release

[Assignments](Week-16/README.md) · Both partners reproduce the release from a clean checkout and record a release or hold decision. Keep simulated verification labeled.

## Week 17 · Encrypted scoring lab

[Assignments](Week-17/README.md) · Compare each decrypted result with the plain calculation. Record the library version, time and limits. Keep the experiment separate.

## Week 18 · Proof verification lab

[Assignments](Week-18/README.md) · Document accepted and rejected cases and whether a proof is actually supported. If unavailable, defer integration and show the signed receipt exercise separately.

## Week 19 · Scale and isolation

[Assignments](Week-19/README.md) · Report timing, peak memory and errors with batch sizes. Reconcile saved counts and verify that one workspace cannot read another.

## Week 20 · Release candidate and feedback

[Assignments](Week-20/README.md) · Both partners sign off or defer each experimental feature. Publish only reviewed evidence and document next steps.
