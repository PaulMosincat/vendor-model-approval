# Month 1 · Planning board

[Home](Home.md) · [Branch guide](Branches.md) · [Handoff](Handoff.md) · [Live issues](https://github.com/PaulMosincat/vendor-model-approval/issues) · [Pull requests](https://github.com/PaulMosincat/vendor-model-approval/pulls)

**Next decision** — A model goes from one miss to two, within a limit of two. Should it pass or require review? Paul and Mustafa should record one answer in the [decision template](Decisions/Decision%20template.md) and update the OpenSpec examples together.

## Before Month 2

| Week | Paul | Mustafa | Evidence still needed |
| --- | --- | --- | --- |
| 1 · Rules drafted | Review the three-case example | Check the decision tree | [joint review #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5) · confirm limits and both policy choices |
| 2 · Fixtures pending | Mark fields hidden on failure | Prepare fixed batches, labels and predictions | Hand calculations for [T01–T09](Development/Week%201.md), including both T08 variants |
| 3 · Wireframes pending | Sketch W1–W4 with keyboard order | Walk through each scenario | Linked sketches and recorded observations |
| 4 · Interface pending | Define safe response fields for each outcome | Confirm counts, evidence and export fields | One agreed field list and example responses for each outcome |

## Ready to build?

Check a box only when its evidence is linked here or in the shared issue. Update this board when a milestone changes. Use the issue for day-to-day discussion.

- [ ] Both reviewers agree on the rules and how to handle incomplete evidence.
- [ ] Each scenario has reproducible inputs and an expected decision.
- [ ] Sketches show both types of Block, Approve and Review. No scores survive a mismatch.
- [ ] Both partners can build against the same response examples without guessing field names.
- [ ] The reviewed plan and evidence are merged into main.

## First two development tasks

After the checks above, open one issue per row using the [work item form](https://github.com/PaulMosincat/vendor-model-approval/issues/new/choose) once it lands on main. Use [Week 5](Development/Week-05/README.md) on development. The task branches below are optional for separate reviews.

| Owner | Optional task branch | First finish check |
| --- | --- | --- |
| Paul | `feature/scenario-controls` | Local Flask page lets a keyboard user select a case and run it. |
| Mustafa | `feature/synthetic-scoring` | Both versioned classifiers produce repeatable predictions on the fixed cases. |

## Where work belongs

| Question | Source of truth |
| --- | --- |
| Why are we doing this and when? | [README roadmap](../README.md#four-month-roadmap) |
| What must the app do? | [OpenSpec proposal](../openspec/changes/vendor-approval-workflow/proposal.md) and [acceptance scenarios](../openspec/changes/vendor-approval-workflow/specs/approval-workflow/spec.md) |
| What needs a decision? | Shared issue and [decision records](Decisions/) |
| What did we check? | [Test notes](Testing/) and the relevant pull request |
| Who picks it up next? | [Handoff](Handoff.md) |

Links outside the vault work on GitHub. In Obsidian use the [repository](https://github.com/PaulMosincat/vendor-model-approval) and select the matching branch.
