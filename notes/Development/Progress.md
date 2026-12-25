# Vendor Model Approval · Weeks 1–5

**Five of 16 weekly milestones are complete. Month 2 is underway.** The next milestone is [Week 6 · Connect the checks](Week-06/README.md).

## Sample project update

> We are building a local app that helps a bank decide whether to accept a vendor’s fraud-model update. We have a working review screen and two repeatable scoring models tested on 124 synthetic transactions. In one example, the update reports the right version but misses four fraud cases where the bank permits two. The reviewer can see why the release should be blocked. Our next step is to connect the screen to the scoring models so the decision comes from a fresh calculation.

## What changed each week

| Approved milestone | What it gave us |
| --- | --- |
| [Week 1 · Problem and rules](Week-01/README.md) | A bank reviewer can distinguish a version check from a release recommendation. The bank owns the limits and the final decision. |
| [Week 2 · Test cases](Week-02/README.md) | Five synthetic batches and expected outcomes, including when to withhold results. |
| [Week 3 · Interface](Week-03/README.md) | A shared direction combining Merrowgate’s dashboard with guided review, comparison tables and clear next actions. |
| [Week 4 · Handoff](Week-04/README.md) | One agreed record for the interface and future reports, with 12 examples for both partners to test. |
| [Week 5 · Working components](Week-05/README.md) | A local Flask preview and two independently tested scorecards. The joint review confirmed both workstreams can proceed to integration. |

## What can we demonstrate today?

[Open the review desk](Week-05/Paul/README.md) to contrast a wrong version, a matching update that performs poorly and a missing baseline. [Run the classifiers](Week-05/Mustafa/README.md) to reproduce the scoring results separately. The UI still uses fixed examples. A version-name comparison cannot prove which model ran.

## What remains

| When | Work | Evidence we need |
| --- | --- | --- |
| Weeks 6–8 | Connect verification, scoring and the decision screen | One local launch. Reproduce all three recommendations from inputs. A wrong version stops before evaluation and returns no metrics. |
| Weeks 9–10 | Build the report and check accessibility | Screen and export agree, private rows stay out, and keyboard and screen-reader users can follow the decision. |
| Weeks 11–12 | Test the research approach separately | Document whether encrypted inference and proof verification are feasible for this workload. Record measured costs or blockers. |
| Weeks 13–16 | Resolve findings, test a clean checkout and rehearse | Either partner can run and explain the demo from the documented steps. Package the demo and presentation. |

Before claiming a production use case, validate the workflow with bank reviewers. The current results establish synthetic behavior only. [Verifiable CryptoNets](https://arxiv.org/abs/2612.12546) is the research inspiration. Its image benchmarks are separate from our fraud examples.

[All assignments](README.md) · [Shared handoff](../Handoff.md)
