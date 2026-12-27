# Vendor Model Approval

**[Open Merrowgate in your browser](https://paulmosincat.github.io/vendor-model-approval/)** · [Go straight to vendor reviews](https://paulmosincat.github.io/vendor-model-approval/reviews.html)

Choose a case and select **Run comparison**. The public demo uses 12 precomputed examples from artificial payments. Verification is simulated. Saved reviews stay in your browser. Use the development branch to run the Python scoring service locally.

[System architecture](notes/Architecture/README.md) · [Plugins and tools](notes/Architecture/README.md#development-tools) · [Free database options](notes/Architecture/Database.md)

**Weeks 1–5 complete · Weeks 6–7 awaiting joint review · Week 8 in progress**

[Open the development workspace](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/README.md) · [Acceptance checks](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Capabilities.md) · [Cryptography lessons](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/CryptoLab.md)

On the development branch, run `python -m pip install -r requirements.txt` once, then `python -m flask --app app run`. Open http://127.0.0.1:5000/ and choose Vendor review. Use only synthetic data on localhost. SQLite saves recommendations under `~/.merrowgate/reviews.sqlite3`. Authentication is scheduled for Week 9.

A local web app that helps a bank's risk team decide whether a vendor's fraud-model update is ready to deploy.

**New to the project?** [Start here](notes/Start%20Here.md) for Windows setup, team roles, and Mustafa's first pull request. [Open the shared Obsidian vault guide and templates](notes/Home.md).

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

Use **Review** when verification passes but the evidence is incomplete, such as a missing baseline. The report records the batch reference, expected and reported versions, verification type and outcome, threshold, result, and reason. Omit raw records and scores from the default export.

## Presentation

| Feature | What to show |
| --- | --- |
| **Run a bank-controlled test** | Use a fixed batch and show which model version and fraud threshold the bank selected. |
| **Block a mismatched version** | The version check fails. The UI and report withhold the scores and evaluation metrics. |
| **Block a verified regression** | The expected version passes verification, but the model exceeds the missed-fraud limit. Show the failed threshold beside the valid control run. |

## 20-week roadmap

[Cybersecurity stack and weekly controls · Weeks 9–20](notes/Architecture/Security.md)

Paul leads full-stack engineering. Mustafa leads cybersecurity. Both review integrated behavior each week. Target a working release in Week 16, then run four weeks of applied cryptography, scaling and feedback. Experimental results stay separate from the release until verified.

### Month 1 · Agree on what to build

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| ✅ [**1 · Write down the decision**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-01/README.md) | Draft the OpenSpec proposal. Describe the separate verification and approval checks. | Define the synthetic fraud label, what counts as a missed fraud case, and who sets the limit. | One issue explains what the demo does and when it should approve, block, or ask for review. |
| ✅ [**2 · Create the test cases**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-02/README.md) | Agree on what information the demo can show before and after verification. | Draft a small fixed batch, expected labels, model versions, and expected results. Calculate one example by hand. | Both partners can explain which scores are withheld and why each case has its expected result. |
| ✅ [**3 · Sketch the screens**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-03/README.md) | Wireframe scenario selection, verification status, decision, and report. Annotate keyboard order and focus. | Walk through the cases with the wireframe. Check that a reviewer can find the baseline, threshold, and decision reason. | The wireframe shows all three presentation cases. A missing baseline has a clear review state. |
| ✅ [**4 · Agree on the handoff**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-04/README.md) | Define the fields the UI receives and what a failed verification response contains. | Confirm the fields for predictions, the baseline, and the report. Turn expected outcomes into test cases. | The proposal records agreed fields and acceptance checks. Both workstreams can start independently. |

### Month 2 · Build the connected workspace

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| ✅ [**5 · Build separately**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-05/README.md) | Create the local Flask screen and accessible scenario controls. | Add the synthetic records and two small, versioned classifiers. Make their predictions reproducible. | The page opens locally, and a test confirms the same inputs produce the same scores. |
| **6 · Connect the checks** | Add the simulated version check before rendering scores or invoking approval rules. | Count missed fraud cases and compare the candidate with the baseline on the same batch. | A matching response reaches evaluation. A mismatched response exposes neither scores nor evaluation metrics. |
| **7 · Show the decisions** | Display verification status and release decision separately with text labels and a reason. | Implement approve and threshold block. Return review when the expected baseline is missing. | Tests cover each decision, including a score exactly at the configured limit. |
| [**8 · Connected workspace**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-08/README.md) | Build dashboard, review navigation and SQLite history. Handle delayed responses and failed saves. | Map browser, Flask and storage trust boundaries. Define access roles and verify saved fields against hand counts. | Restart Flask. Reopen Approve, Review and both Block paths. Version failures have no metrics. A failed request clears stale data. |

### Month 3 · Accounts and governance

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| [**9 · Accounts and 2FA**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-09/README.md) | Build account setup, sign-in, second factor, recovery and profile screens. | Implement password hashing, authenticator enrollment, recovery codes, throttling and secure session setup. | A correct password alone cannot open a protected page. Reject invalid codes and a reused recovery code. Logout ends access. |
| [**10 · Vendor and model registry**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-10/README.md) | Build vendor and model forms, version history, search and validated create, read, update and archive APIs. | Define roles, enforce record permissions on the server and validate submitted fields. | Register two versions. Archive one without losing old reviews. A viewer cannot edit through the UI or API. |
| [**11 · Approval center**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-11/README.md) | Link registered versions to evaluation. Add comparison, bank policy settings and human sign-off with comments. | Enforce separation of duties, session expiry and policy ownership. Record changes as audit events. | A submitter cannot approve their own update. A policy change applies only to future runs. Reproduce an escalation. |
| [**12 · Analytics and reports**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-12/README.md) | Filter stored outcomes by date and model. Export a report with recommendation, decision and explanation. | Check data retention, storage permissions, report access, redaction and backups. | Dashboard totals match filtered records. A blocked report omits scores. Restore a backup and compare run IDs. |

### Month 4 · Integration and release

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| [**13 · Platform integration**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-13/README.md) | Connect signup through report retrieval. Fix keyboard, mobile, error and screen reader issues. | Review session, input, CSRF and authorization controls. Recheck repaired defects. | Two test users complete a full review with no manual database edits. Document accessible operation and denied paths. |
| [**14 · Deployment rehearsal**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-14/README.md) | Package a reproducible staging build. Measure response time on a fixed synthetic workload. | Review secrets, HTTPS, database access and rollback. Identify feasible proof libraries and their requirements. | Install on a clean machine, restore history and rehearse rollback. Keep the service local if deployment checks fail. |
| [**15 · User acceptance**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-15/README.md) | Run a reviewer walkthrough. Fix blockers and repeat tasks without coaching. | Validate access matrix, recovery and audit records. Document residual risks. | A second reviewer can explain why a matching update was blocked and retrieve its history. Retest each fix. |
| [**16 · Platform release**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-16/README.md) | Prepare a tagged candidate, setup guide and live demonstration of the full workflow. | Deliver a security assessment and demonstrate account recovery and denied access. | Both partners reproduce the release from a clean checkout and record a release or hold decision. Keep simulated verification labeled. |

### Month 5 · Applied cryptography and validation

| Week | Paul | Mustafa | Finish check |
| --- | --- | --- | --- |
| [**17 · Encrypted scoring lab**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-17/README.md) | Learn plaintext, ciphertext and keys. Run a library example, then score a tiny synthetic batch with integer arithmetic. | Draw the client and vendor boundary. Confirm the decryption key stays with the client and inspect sanitized outputs. | Compare each decrypted result with the plain calculation. Record the library version, time and limits. Keep the experiment separate. |
| [**18 · Proof verification lab**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-18/README.md) | Learn what a proof statement claims. Run an available maintained verifier with its published example before adapting it. | Check whether the verifier binds model, batch and result. Test rejection of mismatched example inputs before opening outputs. | Document accepted and rejected cases and whether a proof is actually supported. If unavailable, defer integration and show the signed receipt exercise separately. |
| [**19 · Scale and isolation**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-19/README.md) | Measure local batch sizes and concurrent review saves. Compare ordinary and experimental paths where supported. | Test role isolation across workspaces, resource limits and audit completeness. | Report timing, peak memory and errors with batch sizes. Reconcile saved counts and verify that one workspace cannot read another. |
| [**20 · Release candidate and feedback**](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-20/README.md) | Summarize the working platform and lab results. Collect feedback in a supervised synthetic walkthrough. | Recheck security findings, key handling, recovery and each verification claim. | Both partners sign off or defer each experimental feature. Publish only reviewed evidence and document next steps. |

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
