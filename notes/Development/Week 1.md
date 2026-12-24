# Week 1 · Approval workflow review

[Home](../Home.md) · [Branch guide](../Branches.md) · [Handoff](../Handoff.md)

**Week 1 complete.** Paul confirmed both partners agreed on the demo rules. [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5)

[Agreed decision table](Week-01/README.md) · [Current scenarios](Week-01/Paul/Proposal.md)

Block above the missed-fraud limit. Otherwise require manual Review if either misses or false alarms increase relative to the baseline. Approve only when neither increases.

## From sketches to test notes

All checks are pending. Start with T01–T04. Reuse the same views for boundary and error cases.

| View | Sketch or inspect | Cases |
| --- | --- | --- |
| W1 · Setup | Scenario, batch, requested version and limit. Clear the previous run when switching. | T01, T09 |
| W2 · Simulated verification | Version match, mismatch and missing version. No scores on failure. | T02, T06, T09 |
| W3 · Decision | Approve, threshold block, incomplete evidence and exact boundary. Show the next action. | T01, T03, T04, T05, T07, T08, T10, T11 |
| W4 · Report | Match the visible decision and omit raw data. Show skipped evaluation explicitly. | T01–T11 |

Duplicate the [test run template](../Testing/Test%20run%20template.md) in Testing. Use a name such as `T02 - Wrong version - wireframe.md`. Include the branch, commit, view ID, expected result, observed result and a link to the sketch. Keep wireframe walkthroughs separate from executable test results.
