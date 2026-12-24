# Week 1 · Approval workflow review

[Home](../Home.md) · [Branch guide](../Branches.md) · [Handoff](../Handoff.md)

**Question for both reviewers** — If the current model misses one fraud case and the update misses two, should the bank approve it when two is the allowed maximum? The proposal currently says approve. Record the agreed answer before writing tests.

## Source documents

- [Original proposal merged in PR #1](https://github.com/PaulMosincat/vendor-model-approval/blob/cb35830/openspec/changes/vendor-approval-workflow/proposal.md)
- [Expanded proposal and decision tree](https://github.com/PaulMosincat/vendor-model-approval/blob/4491edb/openspec/changes/vendor-approval-workflow/proposal.md#decision-tree)
- [Wireframe test matrix](https://github.com/PaulMosincat/vendor-model-approval/blob/4491edb/openspec/changes/vendor-approval-workflow/proposal.md#wireframe-tests)
- [Design, specifications and tasks at revision 4491edb](https://github.com/PaulMosincat/vendor-model-approval/tree/4491edb/openspec/changes/vendor-approval-workflow)

The links preserve the reviewed draft. Keep agreed requirements in OpenSpec. Use these notes for decisions and evidence.

## Review together

- [ ] Paul walks through T02 and T03. Explain why the first needs a corrected run and the second needs a better model.
- [x] Mustafa supplied the three-case example in [PR #2](https://github.com/PaulMosincat/vendor-model-approval/pull/2).
- [ ] Mustafa confirms the synthetic fraud label, counting rule, example limit and who sets it.
- [ ] Both resolve the within-limit regression question using the [decision template](../Decisions/Decision%20template.md). Link the resulting note and shared issue here.
- [ ] Paul updates affected OpenSpec examples and requests review. Record the new PR and merge outcome in the handoff.

## From sketches to test notes

All checks are pending. Start with T01–T04. Reuse the same views for boundary and error cases.

| View | Sketch or inspect | Cases |
| --- | --- | --- |
| W1 · Setup | Scenario, batch, requested version and limit. Clear the previous run when switching. | T01, T09 |
| W2 · Simulated verification | Version match, mismatch and missing version. No scores on failure. | T02, T06, T09 |
| W3 · Decision | Approve, threshold block, incomplete evidence and exact boundary. Show the next action. | T01, T03, T04, T05, T07, T08 |
| W4 · Report | Match the visible decision and omit raw data. Show skipped evaluation explicitly. | T01–T09 |

Duplicate the [test run template](../Testing/Test%20run%20template.md) in Testing. Use a name such as `T02 - Wrong version - wireframe.md`. Include the branch, commit, view ID, expected result, observed result and a link to the sketch. Keep wireframe walkthroughs separate from executable test results.
