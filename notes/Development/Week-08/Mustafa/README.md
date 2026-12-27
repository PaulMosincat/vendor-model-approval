# Mustafa · Week 8 · Connected workspace

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Map browser, Flask and storage trust boundaries. Define access roles and verify saved fields against hand counts.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security review to complete

Trace the browser request into Flask, then SQLite. The browser selects a synthetic case. Flask owns the limit and decision. Anyone with local access can currently read the file. Keep the app on loopback. A saved recommendation cannot grant release permission.

- Compare the two misses in Mobile wallet payments with the bank limit of two. Check that Review, Approve and both Block paths survive a restart.
- Inspect a disposable database. Verify that a mismatched version stores zero metrics rows for its ID and no raw transactions.
- Draft the permissions table for submitter, reviewer and administrator. Decide who can see old local runs when 2FA arrives. Keep existing history separate until ownership is established.
