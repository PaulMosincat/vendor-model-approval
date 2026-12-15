# Vendor Model Approval

A local Flask demo that shows how a bank could evaluate a vendor’s fraud-model update on private test cases before approving it.

## The problem

A bank needs to answer two questions before deploying a vendor update. Did the vendor run the version submitted for approval? Does that version meet the bank’s fraud-detection requirements? The first question is about verification. The second is about performance.

## What we’re building

The demo uses synthetic fraud cases, two versions of a small classifier, and a simulated verifier. The verifier models the pass-or-reject decision of a future proof system. The approval logic computes real metrics from the synthetic predictions and applies a configurable threshold. The UI and exported report label verification as **simulated**.

| Step | What the demo does |
| --- | --- |
| Select a case | Load synthetic predictions, expected labels, the requested model version, and the approval threshold. |
| Check the model version | Run the simulated verification check. If it fails, block the response before scores are shown or evaluated. |
| Evaluate the result | If verification passes, compare the predictions with the expected labels and count missed fraud cases. |
| Record the decision | Display the verification result, approval outcome, and reason. Export a report with the model version and threshold outcome. |

## What we’ll show

| Demo case | Expected result |
| --- | --- |
| Correct model meets the threshold | Verification passes and the update is approved. |
| Response has the wrong model version | Verification fails and the app withholds the scores. |
| Correct model misses too many fraud cases | Verification passes and the update is blocked. The report identifies the failed threshold. |

The third case is the presentation highlight. Knowing which model ran and deciding whether to deploy it are two separate checks.

## Build plan

| Workstream | Deliverable |
| --- | --- |
| Demo runner and verification | A local Flask app with HTML and CSS, a replaceable simulated verifier, and a test that confirms rejected results never expose scores. |
| Scoring and approval | Synthetic cases and predictions, a missed-fraud threshold, an approval report, and tests for both approval and rejection. |
| Integration | One local launch command and a pytest suite that covers all three demo cases. |

Open one GitHub issue per workstream and use a branch for each change. Put the acceptance check in the issue. Include the command and test result in the pull request so either collaborator can reproduce it.

## Research inspiration

[Verifiable CryptoNets](https://arxiv.org/html/2612.12546v1) demonstrates cryptographic proofs for inference on encrypted data. Our prototype focuses on the approval decision around a vendor model update. Integrating real encrypted inference and proof verification is a follow-on milestone.
