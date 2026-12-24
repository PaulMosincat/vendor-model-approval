# Start here · Vendor Model Approval

**Mustafa's first goal is to define when the bank should block an update.** Start with a few synthetic examples that Paul can use to design the screen. Save classifier code for the next milestone.

## 1. Get the project on Windows

Install Git and Node.js LTS with npm. Have Python ready for later tests. Any text editor works. VS Code and AI assistants are optional.

Open PowerShell. If you already cloned the project, skip the clone command and open your existing repository folder.

```powershell
git clone https://github.com/PaulMosincat/vendor-model-approval.git
Set-Location vendor-model-approval
git switch main
git pull --ff-only
git status -sb
```

Check that you're on `main`. If you see unfamiliar local changes, check with your partner before editing.

## 2. Check OpenSpec

Run `openspec --version`. If PowerShell cannot find it, install the CLI once on your computer.

```powershell
npm.cmd install -g @fission-ai/openspec@latest
openspec.cmd --version
openspec.cmd list
```

The repo already includes the project configuration. Skip initialization. An empty list means there are no active changes yet. If the command is still missing, reopen PowerShell in the project folder and check again.

## 3. Agree on one Week 1 issue

Read the [roadmap in the README](../README.md), [project instructions](../AGENTS.md) and [latest handoff](Handoff.md). Check [GitHub Issues](https://github.com/PaulMosincat/vendor-model-approval/issues) for the shared Week 1 issue. Create it together if missing.

| Owner | First task | Later work |
| --- | --- | --- |
| Paul | Draft the shared OpenSpec proposal for the version check and approval decision. | Interface, simulated verification, accessibility and integration |
| Mustafa | Define fraud labels, missed fraud and the bank's limit. | Synthetic data, both classifiers, approval rules, tests and reporting |

## 4. Draft the first examples

```powershell
git switch -c docs/fraud-acceptance-rules
```

Create `notes/Fraud-rules.md`. A missed fraud case is a transaction labeled fraudulent that the model marked legitimate. Use zero allowed misses as an example bank policy. Agree on the final limit together.

| Simulated version check | Missed fraud | Expected outcome |
| --- | --- | --- |
| Matches | 0 | Approve if all other rules pass |
| Wrong version | Never evaluated | Block and hide scores |
| Matches | 1 | Block because 1 exceeds 0 |

Agree on when a reviewer should see **Review**. Record that rule in the issue. Paul can then reference these examples in the shared proposal.

Optional prompt for Codex or Claude, with the relevant files attached if needed

> Read Week 1 in README.md, AGENTS.md and notes/Handoff.md. Draft notes/Fraud-rules.md with synthetic examples for the three outcomes above. Explain what the bank controls and suggest one Review case for discussion. Flag open questions. Keep it short. Skip code and a second OpenSpec proposal.

## 5. Share the draft with Paul

Check the examples against the table. Save the file, then run

```powershell
git add -- notes/Fraud-rules.md
git diff --cached
git commit -m "Define missed fraud and approval examples"
git push -u origin docs/fraud-acceptance-rules
```

Open [Pull requests](https://github.com/PaulMosincat/vendor-model-approval/pulls), choose **New pull request**, select your branch against `main`, link the Week 1 issue and request Paul's review. Each partner reviews the other's work before merging. For code changes, include the result of `python -m pytest -q`.

## Shared notes

Use this folder as an Obsidian vault. The project goal and demo scenarios are in the repository README. Use [[Handoff]] for updates your partner needs and link to the GitHub issue, pull request, or OpenSpec proposal for details.

Pull before editing shared notes. Commit and push the Markdown updates to share them. Obsidian opens these local files. Git handles synchronization.

See [[Tools]] for setup steps when you reach each milestone.

[Open the team notebook](Home.md) for documentation templates.
