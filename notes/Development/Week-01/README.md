# Week 1 · Should the bank approve the fraud model update?

[Paul’s proposal](Paul/Proposal.md) · [Mustafa’s six transactions](Mustafa/Fraud%20rules.md) · [Evidence and pilot plan](Paul/Evidence.md) · [All weeks](../README.md)

**The same update can pass a version check and still fail the bank’s fraud rule.** A risk reviewer needs to know which check failed so they can request the right fix.

We propose a local web app that records the requested version, compares the update with the current model on the same synthetic cases, and gives the reviewer a recommendation with a reason. The bank retains the deployment decision.

> **Stage · Concept review.** All examples use invented transactions and predictions. **Simulated verification** compares reported version names. It cannot establish which model ran. The calculations below are reproducible. The application and customer pilot are still planned.

## Three-minute presentation

| Time | Speaker | Show and explain |
| --- | --- | --- |
| 0:00–0:40 | Paul | Open the [decision tree](Paul/Proposal.md#decision-tree). The bank requested v2 but received a response labeled v1. Stop before showing scores and request a corrected run. |
| 0:40–1:40 | Mustafa | Open [M01](Mustafa/Fraud%20rules.md). Compare the two $48 gift cards. Explain why one flag catches fraud and the other inconveniences a legitimate customer. |
| 1:40–2:25 | Paul | Show [T03](Paul/Proposal.md#wireframe-tests). The version matches. The update misses four cases against a limit of two. Ask for an improved model. |
| 2:25–3:00 | Both | Ask a fraud operations lead and a model reviewer to [try the proposed review exercise](Paul/Evidence.md#pilot-plan). Can they explain the decision and next action from the report alone? |

## How the bank would decide

Follow these checks in order. A **miss** means the model cleared a transaction the bank labeled as fraud. The proposed policy gives the bank’s risk team responsibility for setting a limit before each batch.

| First applicable condition | Recommendation | Next action |
| --- | --- | --- |
| Expected or reported version missing, or versions differ | **Block** | Withhold scores and skip evaluation. Request the correct version. |
| Versions match but labels, predictions, baseline or limit are missing, or case IDs differ | **Review** | Obtain comparable evidence. A skipped count is unknown. |
| Evidence complete and update exceeds the limit | **Block** | Show the excess misses and request an improved update. |
| Evidence complete and update meets or beats the limit | **Approve under the draft rule** | Record the comparison and flag any remaining concerns for the reviewer. |

## Two examples to present

Each batch has its own illustrative limit. Compare the models **within a row**. The batches differ in size and composition.

| Batch | Current misses | Update misses | Limit | Result |
| --- | ---: | ---: | ---: | --- |
| [M01](Mustafa/Fraud%20rules.md) · 3 fraud cases among 6 transactions | 2 | 1 | 1 | **Approve** at the limit |
| [T03](Paul/Proposal.md#wireframe-tests) · 20 fraud cases among 100 transactions | 1 | 4 | 2 | **Block** by 2 misses |

**What the totals hide.** On M01, both models raise one false alarm. The update clears a rent payment but flags a birthday gift. A model that flags all six transactions would also pass the missed-fraud rule, while disrupting all three legitimate purchases. This is the strongest reason to discuss a second safeguard.

**What the baseline tells us.** On T03, the update catches 16 of 20 fraud cases, down from 19. That is a drop from 95% to 80% recall. The update misses **three more than the baseline** and **two more than the limit**. The latter determines the block.

[Earlier three-case exercise](Mustafa/Three%20cases.md) · This separate example uses a zero limit to teach counting. Keep it as backup material.

## Evidence behind the proposal

- **Why the problem matters.** [Interagency model risk guidance, sections VI–VII](https://www.federalreserve.gov/supervisionreg/srletters/sr2602a1.pdf) discusses documentation and the challenge of validating proprietary vendor products. The example thresholds are our own.
- **Why the examples have limits.** [Dal Pozzolo et al., IEEE](https://doi.org/10.1109/TNNLS.2017.2736643) describe rare fraud events, delayed labels and changing behavior. These small batches illustrate decisions and cannot predict financial returns.
- **What remains research.** [Verifiable CryptoNets](https://arxiv.org/abs/2612.12546) explores proofs for encrypted inference. The proposed demo offers neither encryption nor proof verification.

### Reproduce the calculations

From the repository root, run `python notes/Development/Week-01/Paul/check_proposal.py`.

The [reference checks](Paul/check_proposal.py) read Mustafa’s M01 table and use constructed inputs for the other cases. [Evidence and test coverage](Paul/Evidence.md) explains what was checked. T09, which checks for stale scores after a blocked run, requires a working interface.

## Joint review before Week 2

- [ ] **Paul** — Confirm with Mustafa whether worsening from one miss to two should trigger Review when the limit is two. The draft currently approves.
- [ ] **Mustafa** — Confirm the batch limits and propose how to handle false alarms. Record any change to the worked examples.
- [ ] **Both** — Record the agreed rules and all three recommendations in one [shared issue](https://github.com/PaulMosincat/vendor-model-approval/issues). Link it here and update the [handoff](../../Handoff.md).

[Paul’s folder](Paul/README.md) · [Mustafa’s folder](Mustafa/README.md) · [Week 2 · Prepare test cases](../Week-02/README.md)
