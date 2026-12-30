# Handoff

## Week 9 · Account security ready for Paul’s review

[PR #6](https://github.com/PaulMosincat/vendor-model-approval/pull/6) · [Proposal](../openspec/changes/week-09-account-security/proposal.md) · [Walkthrough and evidence](Development/Week-09/Mustafa/Security-settings.md)

Mustafa connected the single-account HTTPS workspace and added recovery code replacement. The Ubuntu demo is live. The public site remains a static demo. A private sign-in succeeded, T03 blocked and T01 approved. Mustafa saved the replacement set privately.

From a clean checkout with the Week 9 dependencies, `python -m pytest -q` passed 87 tests and 89 subtests on Windows. In an isolated Edge session one replacement worked and seven remained. Anonymous replacement returned 401 on Ubuntu. Gitleaks 8.30.1 found no secrets in the proposed changes. OpenSpec CLI unavailable.

Paul should review the account screens, sign-out and receipt restrictions before merge. Keep joint sign-off open and defer shared access until Week 10 permissions are tested.

## Week 6 · Integration tested, awaiting joint review

[Capabilities](Development/Capabilities.md) · [Test commands and outcomes](Development/Week-06/Paul/README.md) · [OpenSpec](../openspec/changes/vendor-approval-workflow/tasks.md)

The input-change check now passes. Review the live sequence together. The focused suite passed 30 tests and 113 subtests. `python -m pytest -q` still stops on five Whisper collection errors.

## Week 5 jointly approved

[Progress through Week 5](Development/Progress.md) · [Joint review](Development/Week-05/README.md) · [Next assignments](Development/Week-06/README.md)

Paul confirmed joint approval. The 20 focused tests and 77 subtests passed again. The repository-wide pytest run still stops on five Whisper collection errors. The next check is a live comparison with no metrics on a failed version check. Earlier entries below are historical.

**Week 1** · [Paul’s proposal](Development/Week-01/Paul/Proposal.md) · [Mustafa’s fraud rules](Development/Week-01/Mustafa/Fraud%20rules.md)

## Week 2 · Test plan approved

[Case library](Development/Week-02/README.md) · [Banking sources](Development/Week-02/Sources.md) · [Visibility rules](Development/Week-02/Paul/Test-Cases.md)

Paul’s draft covers T01–T11 with T08 split into two checks. T09 requires the future browser. Mustafa contributed [five batches and the T10 calculation](Development/Week-02/Mustafa/README.md). Use CSV counts in the shared table. Paul confirmed both partners agree. The visibility rules and S05 are approved for the demo. Next, sketch the four views and include the manual Review and withheld-count states.

**Checks** — `python notes/Development/Week-02/Paul/check_cases.py` passed five groups including S05 duplicate IDs and bank-only limits. `python -B notes/Development/Week-02/Mustafa/check_cases.py` passed three groups covering the fixed batches and T09 decision sequence. Strict OpenSpec validation passed. `python notes/Development/Week-01/Paul/check_proposal.py` passed four groups. `python -m pytest -q` stopped at five optional Whisper collection errors. Browser, export and logging checks remain pending.

## Week 1 · Joint review

**Week 1 complete.** Paul confirmed both partners agreed on the demo rules. [Issue #5](https://github.com/PaulMosincat/vendor-model-approval/issues/5) Block above the missed-fraud limit. Otherwise require manual Review if either misses or false alarms increase relative to the baseline. Approve only when neither increases.

**Checked** — Run `python notes/Development/Week-01/Paul/check_proposal.py` for four reference groups. T09 requires a browser and remains pending.

**Week 2** — Paul defines safe fields. Mustafa prepares fixed batches for T01–T11.

## Shared workspace

Use [development](https://github.com/PaulMosincat/vendor-model-approval/tree/development) for current work. Open [weekly assignments](Development/README.md) and select your name. The combined review below records the earlier planning branch.

[Project board](Board.md) · [Branch guide](Branches.md) · [Week 1 review](Development/Week%201.md)

## Combined planning review

### Week 1 · Mustafa · M01

- **Changed** — Added [six synthetic transactions](Development/Week-01/Mustafa/Fraud%20rules.md) to illustrate the [inclusive limit](../openspec/changes/vendor-approval-workflow/specs/approval-workflow/spec.md). T03 remains separate.
- **Checked** — Filter rows labeled 1 for Clear in each prediction column. The current model misses A1 and C1. The update misses C1 and meets the example limit of one. Each model flags one legitimate transaction. `python -m pytest -q` could not start because Windows could not access python.exe.
- **Next** — Review M01 with Paul and confirm the proposed limit.

### Earlier planning review

- **Goal** — Review the expanded workflow and proposed fraud rules together before starting the test fixtures.
- **Changed** — `integration/month-1-planning` combines Paul's 16 sections and nine scenarios with Mustafa's [PR #2](https://github.com/PaulMosincat/vendor-model-approval/pull/2). The original proposal entered main through [PR #1](https://github.com/PaulMosincat/vendor-model-approval/pull/1).
- **Verified** — In the three-case example B is the only miss. The false alarm on C adds no misses. In T03 the update misses four against a limit of two. Both examples block for performance.
- **Next** — Paul reviews the counting rule. Mustafa reviews T01–T09. Together record the within-limit decision and agreed batch limits. Keep implementation pending until the board's readiness checklist is complete.

### Combined branch checks

- `openspec.cmd validate vendor-approval-workflow --strict` passed. Verified 78 local Markdown link targets.
- `python -m pytest -q` stopped with five collection errors in the optional Whisper submodule. `python -m pytest -q --ignore=tools` found no project tests yet. Add application tests with the Month 2 work.

## Paul’s proposal history



[Home](Home.md) · [Branch guide](Branches.md) · [Week 1 checklist](Development/Week%201.md)

- **Goal** — Agree on the fraud rules before sketching the screens.
- **Branch** — `proposal/approval-workflow` · Paul drafts, Mustafa reviews. [Compare with main](https://github.com/PaulMosincat/vendor-model-approval/compare/main...development).
- **Changed** — PR #1 merged the first draft. The follow-up adds a decision tree, four views, nine proposed test cases and this notebook guide.
- **Checked** — Local Markdown link targets checked. `python -m pytest -q` stopped during collection with five errors under `tools/whisper/tests`. Wireframe tests remain pending.
- **Mustafa next** — Confirm the counting rule and limit owner. Review whether a worse model at the limit should pass.
- **Paul next** — Record the joint decision and link the follow-up pull request here. After merge, both pull main.



## Week 1 · Mustafa

[Pull request #2](https://github.com/PaulMosincat/vendor-model-approval/pull/2) · Review requested from Paul.

- **Goal** — Define what counts as missed fraud and who sets the limit.
- **Changed** — Added the [counting diagram and worked example](../openspec/changes/vendor-approval-workflow/fraud-rules.md) for T03 alongside T01 and T05.
- **Verified** — T03 arithmetic checked by hand. The current model misses 20 − 19 = 1. The update misses 20 − 16 = 4, two above the proposed limit. Wireframe tests remain pending. `python -m pytest -q` could not start because Windows could not access python.exe.
- **Next** — Paul and Mustafa should confirm the example limit and decide whether a worse result within the limit needs a separate rule. Record agreement in the shared issue.

## Update format

- **Goal:** What are you working toward?
- **Changed:** What is different, and where is the issue or pull request?
- **Verified:** What did you check, and what was the result?
- **Next:** What should your partner do? Include any blocker.

Use short plain sentences. Keep exact commands, model versions, and test outcomes when they matter.

## Week 3 · Joint design review complete

Paul confirmed both partners agree. [Comparison and Week 4 checks](Development/Week-03/README.md) · [OpenSpec proposal](../openspec/changes/vendor-approval-workflow/proposal.md)

Keep the dashboard and guided evidence review together. Both designs cover approval, a wrong version, an above-limit update and missing baseline evidence. The combined UI is pending. Next, Paul defines the response fields and Mustafa maps them to test cases.

`python -m pytest -q` stopped during collection with five errors under tools/whisper/tests. This was a document and prototype comparison. No application tests passed in that run.

## Week 4 · Paul’s response contract ready for review

[OpenSpec proposal](../openspec/changes/vendor-approval-workflow/proposal.md) · [UI fields and examples](Development/Week-04/Paul/README.md)

Paul proposed one response for the UI and report. Mustafa should check baseline and prediction mappings, missing values and export fields. Joint agreement is pending.

`python -B notes/Development/Week-04/Paul/check_contract.py` passed all four tests across ten examples and invalid variants. `python -m pytest -q` stopped during collection with five errors in tools/whisper/tests. Service and browser integration checks remain open.

## Week 4 approved · Month 2 begins

[Joint decision](Development/Week-04/README.md) · [Proposal](../openspec/changes/vendor-approval-workflow/proposal.md) · [Week 5 assignments](Development/Week-05/README.md)

Paul confirmed both partners agree. The shared record covers 12 examples. Paul can build the local selection screen while Mustafa implements reproducible scoring.

From the repository root, each command below passed. In order, the suites ran 4, 6, 5 and 3 tests.

```powershell
python -B notes/Development/Week-04/Paul/check_contract.py
python -B notes/Development/Week-04/Mustafa/test_handoff.py
python -B notes/Development/Week-02/Paul/check_cases.py
python -B notes/Development/Week-02/Mustafa/check_cases.py
```

The targeted Week 4 pytest run passed 10 tests and 63 subtests. Separately, `python -m pytest -q` stopped during collection with five errors under tools/whisper/tests. Actual Flask integration, logging and accessibility checks remain open.

## Week 5 · Local preview

[Launch and review](Development/Week-05/Paul/README.md) · [OpenSpec tasks](../openspec/changes/vendor-approval-workflow/tasks.md)

Paul’s preview uses fixed examples. Mustafa can test the walkthrough and supply reproducible classifiers. Joint completion remains open.

- `python -m pytest -q tests notes/Development/Week-04/Paul/check_contract.py notes/Development/Week-04/Mustafa/test_handoff.py` passed 14 tests and 63 subtests.
- `node tests/review.cjs` passed with optional browser dependencies and Flask on port 5055.
- `python -m pytest -q` still stops during collection on five unrelated Whisper test files.

### Combined Week 5 check

Merged the [two scorecards](Development/Week-05/Mustafa/README.md). Both scored all 124 synthetic transactions. The Flask preview still uses the fixed records. Next, jointly review the walkthrough before connecting the two workstreams.

`python -m pytest -q tests notes/Development/Week-04/Paul/check_contract.py notes/Development/Week-04/Mustafa/test_handoff.py notes/Development/Week-05/Mustafa/test_classifiers.py` passed 20 tests and 77 subtests.

## Week 6 engineering setup

[Approval proposal](../openspec/changes/vendor-approval-workflow/proposal.md) | [Knowledge base](Wiki/Index.md)

Optional engineering guides are pinned. Default pytest skips third-party tools.
- python -m pytest -q returned 26 passed, 77 subtests passed.
- python -B notes/Development/Week-06/Paul/check_live_input.py passed. Both missed counts changed from 0 to 1.

Next, check that a mismatched response contains no scores and never calls the threshold evaluator.

## Week 7 | Dynamic recommendations

[Decision matrix and screenshots](Development/Week-07/README.md) | [OpenSpec](../openspec/changes/vendor-approval-workflow/proposal.md)

Codex split policy tests and read-only review. Antigravity reported two native Swarm checks for precedence and the exact limit. Its boundary result maps to Approve under the project vocabulary. Claude review was unavailable because the minimized Chrome window could not be controlled.

- python -m pytest -q tests/test_missing_response.py reproduced four failures before the fix. All four passed in the final suite.
- python -m pytest -q passed 34 tests and 77 subtests.
- openspec.cmd validate vendor-approval-workflow --strict passed.
- node tests/review.cjs passed against Flask on port 5055, including keyboard, stale response, narrow width and automated axe checks. Manual screen reader review remains open.

Next, both partners review the linked matrix before closing the week.

## Week 8 · Local workspace

[Proposal](../openspec/changes/local-review-history/proposal.md) · [Joint review](Development/Week-08/README.md)

Paul's dashboard, review desk and SQLite history are connected. Each completed request is saved, even if the user switches away. The browser discards stale results. Single-user, synthetic, local only.

- python -m pytest -q passed 37 tests and 77 subtests including a process restart and storage failure.
- openspec.cmd validate local-review-history --strict passed.
- node tests/review.cjs passed with temporary SQLite storage on port 5055. Keyboard, delayed responses, failed request, navigation and automated accessibility checks passed.
- python notes/Development/Week-17/Paul/receipt_lab.py accepted the original and rejected an edited decision and a different key.

Mustafa still needs to verify storage boundaries and hand counts. Both partners must review before closing.

### Week 8 interface update

[History specification](../openspec/changes/local-review-history/specs/review-history/spec.md). Dashboard totals filter saved history. Queue shortcuts open the chosen case. Verification and recommendation remain separate. Claude supplied the direction and the repository Impeccable guidance informed the implementation.

- python -m pytest -q passed 37 tests and 77 subtests.
- openspec.cmd validate local-review-history --strict passed.
- node tests/review.cjs passed with temporary SQLite storage, including axe, keyboard, delayed and failed responses, history filters and case selection.
- Impeccable flagged flat typography. Kept the rendered 34–48px heading, 19px section titles and 15px body after desktop and mobile inspection.

Next, review both partner workflows and test with a screen reader.

### Claude and Impeccable review

[History specification](../openspec/changes/local-review-history/specs/review-history/spec.md). Claude used the uploaded skill on a text brief. The latest matching run now leads the dashboard and filtered history. A connected bridge means only a simulated version match. A broken bridge means failed verification with metrics withheld.

- python -m pytest -q passed 38 tests and 77 subtests.
- node tests/review.cjs passed in Chrome with disposable SQLite history, including verification graphics, axe, navigation and delayed responses.
- openspec.cmd validate local-review-history --strict passed.

Next, compare Card payments and Domestic transfers. Both block for different reasons. Joint review remains open.

### About Merrowgate and reviewer guidance

[History specification](../openspec/changes/local-review-history/specs/review-history/spec.md). Open /about and follow the Card payments example. Check version versus recommendation, then reopen History. Claude is unnecessary for this walkthrough.
- python -m pytest -q passed 38 tests and 77 subtests.
- node tests/review.cjs passed including About at 320px, its shortcut, field help, axe and keyboard navigation.
- openspec.cmd validate local-review-history --strict passed.

Next, have a first-time reviewer explain the decision without coaching.

### Partner walkthrough for Weeks 7 and 8

[Decision guide](Development/Week-07/README.md) · [Restart walkthrough](Development/Week-08/README.md) · [Setup](Tools.md#run-merrowgate) · [Proposal](../openspec/changes/local-review-history/proposal.md)

- python -m pytest -q tests/test_desk.py tests/test_week7.py tests/test_missing_response.py passed 14 tests.
- python -m pytest -q tests/test_history.py passed 4 tests.
- python -m pytest -q passed 38 tests and 77 subtests.

Mustafa should record his own observations and access rules before joint sign-off.

## Security planning · Weeks 9–20

[Security architecture](Security/README.md) · [Week 9](Development/Week-09/README.md) · [Local storage proposal](../openspec/changes/local-review-history/proposal.md)

Mustafa starts with secret handling, firewall review and authentication. Paul checks repository protection settings and integrates account screens. These controls remain planned. All 36 weekly links were checked. Existing baseline from python -m pytest -q was 59 tests and 89 subtests passed.
After merging Mustafa's browser header and disclosure checks (f6b3452), python -m pytest -q passed 62 tests and 89 subtests.

## About page and audience validation

[Positioning and SWOT](Research/Merrowgate%20SWOT.md) · [Review scope](../openspec/changes/local-review-history/specs/review-history/spec.md)

The About page now introduces bank fraud teams to the Card payments example. The comparison is synthetic. No live loss reduction or customer demand has been measured.

- python -m pytest -q passed 63 tests and 89 subtests, including the comparison against live Flask scoring.
- node tests/review.cjs passed with temporary SQLite storage, About FAQ and case navigation. Checked layout at 320, 375, 768, 970 and 1440 pixels.
- openspec.cmd validate local-review-history --strict passed.

Next, Paul runs the first walkthrough and Mustafa records which parts of the recommendation reviewers can explain without coaching.

## About and shared navigation
[Spec](../openspec/changes/local-review-history/specs/review-history/spec.md) · Open /about and follow one update. The comparison is visible without opening a dropdown or saving a run. The card payments link opens the actual review.
Checks ran with python -m pytest -q (64 passed, 89 subtests) and node tests/review.cjs (keyboard, navigation and axe passed). Next, ask a reviewer to explain why the matching version was blocked.
