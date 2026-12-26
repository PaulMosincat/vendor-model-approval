# Vendor Model Approval

**Weeks 1–5 complete · Month 2 underway** · [Progress report](notes/Development/Progress.md) · [Week 5 results](notes/Development/Week-05/README.md) · [Next up · Week 6](notes/Development/Week-06/README.md)

**[Expected capabilities and acceptance checks · Weeks 6–12](notes/Development/Capabilities.md)**

Week 6 integration is under joint review. The [development branch](https://github.com/PaulMosincat/vendor-model-approval/tree/development) now scores synthetic batches through Flask. Verification still compares version names only.

**Week 1** · [Paul’s proposal](notes/Development/Week-01/Paul/Proposal.md) · [Mustafa’s fraud rules](notes/Development/Week-01/Mustafa/Fraud%20rules.md)

A local web app that helps a bank's risk team decide whether a vendor's fraud-model update is ready to deploy.

**[All 16 weeks](notes/Development/README.md)** · [Paul · Week 1](notes/Development/Week-01/Paul/README.md) · [Mustafa · Week 1](notes/Development/Week-01/Mustafa/README.md)

**[Month 1 planning board](notes/Board.md)** · [Approval proposal](openspec/changes/vendor-approval-workflow/proposal.md) · [Branch guide](notes/Branches.md) · [Partner handoff](notes/Handoff.md)

**New to the project?** [Start here](notes/Start%20Here.md) for Windows setup, team roles, and the shared review process. [Open the shared Obsidian vault guide and templates](notes/Home.md).

## The problem

A vendor says its new fraud model catches more fraud. Before approving the update, the bank needs to test it on its own cases and answer two questions.

1. **Did the vendor run the exact model version the bank asked to test?**
2. **Did that version meet the bank's fraud-detection requirements?**

Approving the wrong version or a weaker update can let more fraudulent transactions slip through. The bank also needs a record of what it tested and why it made the decision.

## What we are building

A risk reviewer opens the app in a browser, chooses a demo case, and sees the model-version check and the approval decision separately. When verification passes, the app compares predictions with the baseline on the same cases and checks the bank's missed-fraud limit. It recommends **Approve**, **Block**, or **Review** and explains why.

For example, the proposed model can pass the version check and still be blocked because it missed more fraud cases than the bank allows. The reviewer can export the decision and its reason.

## Where AI fits

Two small fraud classifiers stand in for the vendor's current model and proposed update. They score synthetic transactions. The web app applies a defined approval rule to those results. Codex and Claude help build and review the app. The demo runs without an LLM account or API.

The demo compares model version strings and labels that step **Simulated verification**. The research goal is to use Verifiable CryptoNets to check a real proof before opening results from encrypted test records.

## Scope

The first release is a local Python and Flask demo with HTML, CSS, synthetic fraud cases, and two versions of a small classifier. It runs the approval rules on actual demo predictions. The interface and report label the version check **Simulated verification**. Real encrypted inference and proof verification are a separate feasibility milestone. Use synthetic records throughout this roadmap.

## How it works

| Step | Demo | Research target |
| --- | --- | --- |
| Prepare the test | Select a fixed synthetic batch, the expected model version, and the maximum missed-fraud count. | Encrypt the inputs locally. The bank retains the decryption key, labels, and acceptance rules. |
| Run the model | Produce predictions from a versioned classifier. | The vendor runs the model on encrypted inputs and returns encrypted predictions with a proof. |
| Verify the response | Compare the expected and reported versions. Withhold scores and skip evaluation on failure. | Verify that the proof binds the approved model, submitted encrypted batch, and returned ciphertext before decrypting. |
| Decide and record | Compare results with the baseline on the same cases. Return **Approve**, **Block**, or **Review** with a reason. | Use the same decision rules after successful cryptographic verification. |

Use **Review** for incomplete evidence after a version match. Block above the missed-fraud limit. Otherwise require manual Review if either misses or false alarms increase relative to the baseline. Approve only when neither increases. The report records the batch reference, expected and reported versions, verification type and outcome, threshold, result, and reason. Omit raw records and scores from the default export.

## Presentation

| Feature | What to show |
| --- | --- |
| **Run a bank-controlled test** | Use a fixed batch and show which model version and fraud threshold the bank selected. |
| **Block a mismatched version** | The version check fails. The UI and report withhold the scores and evaluation metrics. |
| **Block a verified regression** | The expected version passes verification, but the model exceeds the missed-fraud limit. Show the failed threshold beside the valid control run. |

## Four-month roadmap

Work through 16 steps in order. Each step should fit about a week. Use any extra days in each four-week phase for review or catch-up. The original milestone windows ran from December 15, 2026, to April 15, 2027. Start at the first week whose finish check is still open.

Paul leads the interface and verification flow. Mustafa leads scoring, approval rules, and reporting. Each person reviews the other's work before it merges.

### Month 1 · Agree on what to build

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| ✅ [**1 · Write down the decision**](notes/Development/Week-01/README.md) | Draft the OpenSpec proposal. Describe the separate verification and approval checks. | Define the synthetic fraud label, what counts as a missed fraud case, and who sets the limit. | One issue explains what the demo does and when it should approve, block, or ask for review. |
| ✅ [**2 · Create the test cases**](notes/Development/Week-02/README.md) | Agree on what information the demo can show before and after verification. | Draft a small fixed batch, expected labels, model versions, and expected results. Calculate one example by hand. | Both partners can explain which scores are withheld and why each case has its expected result. |
| ✅ [**3 · Sketch the screens**](notes/Development/Week-03/README.md) | Wireframe scenario selection, verification status, decision, and report. Annotate keyboard order and focus. | Walk through the cases with the wireframe. Check that a reviewer can find the baseline, threshold, and decision reason. | The wireframe shows all three presentation cases. A missing baseline has a clear review state. |
| ✅ [**4 · Agree on the handoff**](notes/Development/Week-04/README.md) | Define the fields the UI receives and what a failed verification response contains. | Confirm the fields for predictions, the baseline, and the report. Turn expected outcomes into test cases. | The proposal records agreed fields and acceptance checks. Both workstreams can start independently. |

### Month 2 · Build the local demo

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| ✅ [**5 · Build separately**](notes/Development/Week-05/README.md) | Create the local Flask screen and accessible scenario controls. | Add the synthetic records and two small, versioned classifiers. Make their predictions reproducible. | The page opens locally, and a test confirms the same inputs produce the same scores. |
| [**6 · Connect the checks**](notes/Development/Week-06/README.md) | Add the simulated version check before rendering scores or invoking approval rules. | Count missed fraud cases and compare the candidate with the baseline on the same batch. | A matching response reaches evaluation. A mismatched response exposes neither scores nor evaluation metrics. |
| [**7 · Show the decisions**](notes/Development/Week-07/README.md) | Display verification status and release decision separately with text labels and a reason. | Implement approve and threshold block. Return review when the expected baseline is missing. | Tests cover each decision, including a score exactly at the configured limit. |
| [**8 · Run the complete workflow**](notes/Development/Week-08/README.md) | Connect the screen to the final decision output. Check keyboard operation and error states. | Review the integrated results against the hand-calculated examples and run the test suite. | One launch command starts the demo, and tests cover approve, version block, threshold block, and review. |

### Month 3 · Add evidence and test feasibility

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| [**9 · Define the report**](notes/Development/Week-09/README.md) | Add a labeled export action and make it reachable by keyboard. | Export the batch reference, model versions, verification type and result, threshold, decision, and reason. | A teammate can explain the decision from the report. Default exports omit raw records and scores. |
| [**10 · Check accessibility**](notes/Development/Week-10/README.md) | Test keyboard order, visible focus, contrast, 200% text resize, and narrow-screen reflow. | Check a screen-reader walkthrough and record issues with their scenario and reproduction steps. | The team has a WCAG 2.2 AA checklist with observed results and an owner for each fix. |
| [**11 · Run the research example**](notes/Development/Week-11/README.md) | On a separate branch, attempt the smallest supported upstream encrypted-inference example on synthetic or public inputs. | Record the revision, command, machine, result, and any setup blocker. Review dependencies and the client/vendor data boundary. | The team has reproducible evidence of a working example or a specific feasibility blocker. |
| [**12 · Make the proof decision**](notes/Development/Week-12/README.md) | If the example runs, check model, batch, and result binding and record inference, proving, verification, and memory measurements. | Review the evidence and check that report fields clearly identify the verification method. | Decide whether real proof integration is feasible. Keep simulated verification as the demo path if evidence is incomplete. |

### Month 4 · Make the demo ready to share

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| [**13 · Fix what review found**](notes/Development/Week-13/README.md) | Fix accessibility and usability issues. Integrate real proofs only if Week 12 supports it. | Fix scoring or report issues and rerun the tests. Review audit fields and vendor responsibilities against the pilot checklist below. | The core cases work after the fixes. The UI and report identify the verification mode. |
| [**14 · Test from a fresh clone**](notes/Development/Week-14/README.md) | Follow the launch instructions on a clean checkout and fix missing steps. | Independently run tests and check exported reports for each scenario. | Either teammate can launch the demo and reproduce the same decisions. |
| [**15 · Rehearse the presentation**](notes/Development/Week-15/README.md) | Walk through the approval and wrong-version cases, then hand off to Mustafa. | Present the verified regression. Explain the missed-fraud limit and show the decision report. | A reviewer can explain why a model can pass verification and still be blocked. |
| [**16 · Package the final demo**](notes/Development/Week-16/README.md) | Repeat the manual accessibility checks and prepare the final walkthrough. | Collect launch steps, sample reports, test results, and notes on remaining pilot work. | A fresh clone runs locally, all demo checks pass, and the team can show the three scenarios with evidence. |

For each week, link the pull request in [the handoff notes](notes/Handoff.md). Record what changed, the command or walkthrough used to verify it, and the next step.

## Accessibility acceptance checks

Target **WCAG 2.2 Level AA**. Use the DOJ’s ADA web guidance for context. Confirm the applicable ADA obligations for the actual deployment with the bank’s accessibility and legal teams. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [DOJ ADA web guidance](https://www.ada.gov/resources/web-guidance/)

- Complete every demo case using a keyboard. Keep focus visible, unobscured, and in a predictable order.
- Use semantic headings, named controls, clear errors, and text labels for Passed, Failed, Approved, Blocked, and Review.
- Meet text contrast targets of 4.5:1 for normal text and 3:1 for large text. Check reflow at 320 CSS pixels and text resizing to 200%.
- Check the decision and error flows with a screen reader, such as NVDA. Announce dynamic results when the UI updates without navigating.
- Run an automated accessibility scan and record manual results. If a PDF export is added, check reading order and tagging, and keep an accessible HTML report available.

## U.S. banking review before a pilot

| Area | What this project can prepare |
| --- | --- |
| **Model risk** | Record the model version, fixed test batch, baseline, thresholds, decision reasons, and known limitations. Have the bank decide what independent validation and monitoring the use case needs. [Federal Reserve SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) |
| **Third-party risk** | Document vendor responsibilities, the client/vendor boundary, what evidence the bank receives, and how the bank handles failed checks or changes to the service. [FDIC interagency third-party guidance](https://archive.fdic.gov/view/fdic/15465) |
| **Customer information safeguards** | Keep the demo synthetic. Before using customer information, have the bank confirm applicable GLBA safeguards and regulator-specific standards. Define access, key ownership, retention, incident handling, and oversight. [OCC information security standards](https://www.occ.gov/static/ots/transmittal-letters/ots-tl-246.pdf) |

This roadmap assumes a U.S. bank evaluating a fraud-model update. Review jurisdiction, deployment, and intended use before any pilot. The demo evidence supports that review. It does not certify accessibility, regulatory compliance, or production readiness.

## Team responsibilities

See the [project tools guide](notes/Tools.md) for local setup, shared notes, and presentation tools.

Use the weekly roadmap for ownership. Review each other's pull requests and keep one workstream per pull request.

## Research basis

Verifiable CryptoNets demonstrated encrypted image inference in batches of 2,048. In one CIFAR-10 configuration, inference took about 19 seconds, proof generation about 27 seconds on four threads, and verification 0.72 seconds. These are paper benchmarks on image models. Measure our tabular workload separately. [Verifiable CryptoNets, Section 7](https://arxiv.org/html/2612.12546v1#S7)
