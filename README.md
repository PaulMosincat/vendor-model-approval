# Vendor Model Approval

A bank needs to know **which vendor model ran** and **whether that update should ship**. This project makes those two checks visible and records the decision.

## Scope

The first release is a local Python and Flask demo with HTML, CSS, synthetic fraud cases, and two versions of a small classifier. It runs the approval rules on actual demo predictions. The interface and report label the version check **Simulated verification**. Real encrypted inference and proof verification are a separate feasibility milestone. Use synthetic records throughout this roadmap.

## How it works

| Step | Demo | Research target |
| --- | --- | --- |
| Prepare the test | Select a fixed synthetic batch, the expected model version, and the maximum missed-fraud count. | Encrypt the inputs locally. The bank retains the decryption key, labels, and acceptance rules. |
| Run the model | Produce predictions from a versioned classifier. | The vendor runs the model on encrypted inputs and returns encrypted predictions with a proof. |
| Verify the response | Compare the expected and reported versions. Withhold scores and skip evaluation on failure. | Verify that the proof binds the approved model, submitted encrypted batch, and returned ciphertext before decrypting. |
| Decide and record | Compare results with the baseline on the same cases. Return **Approve**, **Block**, or **Review** with a reason. | Use the same decision rules after successful cryptographic verification. |

Use **Review** when verification passes but the evidence is incomplete, such as a missing baseline. The report records the batch reference, expected and reported versions, verification type and outcome, threshold, result, and reason. Omit raw records and scores from the default export.

## Presentation

| Feature | What to show |
| --- | --- |
| **Run a bank-controlled test** | Use a fixed batch and show which model version and fraud threshold the bank selected. |
| **Block a mismatched version** | The version check fails. The UI and report withhold the scores and evaluation metrics. |
| **Block a verified regression** | The expected version passes verification, but the model exceeds the missed-fraud limit. Show the failed threshold beside the valid control run. |

## Four-month roadmap

Dates assume a December 15, 2026 start and a two-person team.

| Month | Product work | Accessibility and risk work | Exit check |
| --- | --- | --- | --- |
| **1 · Dec 15–Jan 14** | Write the OpenSpec proposal. Build a wireframe for all three presentation cases. Agree on batch, model version, score and decision fields. | Set WCAG 2.2 AA as the design target. Define client/vendor boundaries, synthetic-data rules, and which fields may appear in reports. | Both partners can walk through the wireframe by keyboard in an interactive prototype or review keyboard order in the annotated design. The acceptance cases are in the proposal. |
| **2 · Jan 15–Feb 14** | Build the Flask demo, two versioned classifiers, fixed test batch, baseline comparison, and simulated verifier. | Use semantic headings and controls. Show statuses in text. Add pytest coverage for withheld scores, the regression case and missing baseline. | One command launches the demo. Tests cover approve, wrong-version block, threshold block and review. |
| **3 · Feb 15–Mar 14** | Add an exportable decision report. In a separate branch, attempt the smallest supported Verifiable CryptoNets example and assess a small tabular model. Record prove time, verify time, and memory if it runs. | Check keyboard navigation, focus, zoom, contrast and screen-reader output. Run dependency and static checks. Test that an altered result or wrong model cannot reach decryption if real proof integration is available. | The simulated demo is reproducible. Document the proof experiment and whether model, input and output binding were demonstrated. |
| **4 · Mar 15–Apr 15** | Refine the UI. Rehearse the three demo cases. Package launch steps, sample reports and test evidence. Integrate real proofs only if the feasibility checks pass. | Fix accessibility defects and repeat manual checks. Review audit fields and vendor risks. Document gaps before any pilot. | A partner can clone, launch, and present the demo. The final report states which checks are simulated and which were verified with real proofs. |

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

| Month | Paul · UI and verification lead | Partner · scoring and approval lead |
| --- | --- | --- |
| **1 · Dec 15–Jan 14** | Draft the OpenSpec proposal and wireframe. Define keyboard order, focus behavior, and how the UI shows verification and approval separately. | Define the synthetic cases, baseline, missed-fraud limit, and report fields. Review the wireframe against the three demo cases. |
| **2 · Jan 15–Feb 14** | Build the Flask screens and simulated verifier. Test that a wrong version withholds scores and skips evaluation. | Build the two classifiers, baseline comparison, and approve, block, and review rules. Test threshold failures and missing baselines. |
| **3 · Feb 15–Mar 14** | Run keyboard, zoom, contrast, and screen-reader checks. Try the smallest real-proof example and document the results. | Build the exportable report. Check that default exports omit raw records and scores. Run dependency and static checks and review the proof test evidence. |
| **4 · Mar 15–Apr 15** | Fix UI and accessibility findings, verify the three demo paths, and lead the walkthrough. | Verify that a fresh clone runs, assemble the test and report evidence, and present why a verified update can still fail approval. |

Review each other's pull requests. Paul checks that scoring and reports handle blocked results correctly. The partner checks that the UI and verifier preserve the distinction between verification and approval. Keep one workstream per PR. Record **Goal, Changed, Verified, and Next** in [the handoff notes](notes/Handoff.md), with the test command and result.

## Research basis

Verifiable CryptoNets demonstrated encrypted image inference in batches of 2,048. In one CIFAR-10 configuration, inference took about 19 seconds, proof generation about 27 seconds on four threads, and verification 0.72 seconds. These are paper benchmarks on image models. Measure our tabular workload separately. [Verifiable CryptoNets, Section 7](https://arxiv.org/html/2612.12546v1#S7)
