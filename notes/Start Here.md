# Start here · Vendor Model Approval

**Start with the [planning board](Board.md).** The first examples are in Mustafa's PR #2. Save classifier code for the next milestone.

## 1. Get the project on Windows

Install Git and Node.js LTS with npm. Have Python ready for later tests. Any text editor works. VS Code and AI assistants are optional.

Open PowerShell. If you already cloned the project, skip the clone command and open your existing repository folder.

```powershell
git clone https://github.com/PaulMosincat/vendor-model-approval.git
Set-Location vendor-model-approval
git fetch origin
git switch development
git pull --ff-only
git status -sb
```

Check that you're on `development`. If you see unfamiliar local changes, check with your partner before editing.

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

## 4. Review existing work

Read the [Week 1 review](Development/Week%201.md) and [handoff](Handoff.md). Mustafa already submitted [PR #2](https://github.com/PaulMosincat/vendor-model-approval/pull/2). Keep the fraud definitions in the proposal so the team maintains one copy.

## 5. Share changes

Follow the [branch guide](Branches.md). Review the diff, push the task branch and request partner review. Record checks in the pull request.

Open the repository's notes folder as an Obsidian vault and begin at [Home](Home.md).
