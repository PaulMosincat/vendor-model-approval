# Branch guide

[Home](Home.md) · [Handoff](Handoff.md) · [Week 1 review](Development/Week%201.md)

**Which version am I reading?** Obsidian opens the files in your local `notes` folder. Switching Git branches changes those files. A note can disappear from the vault when you switch to a branch that does not contain it. Use the GitHub links below to read another version without switching.

## Week 1 snapshot

| Work | Owner | Where to look | State at the time of this note |
| --- | --- | --- | --- |
| Shared baseline | Both | [main](https://github.com/PaulMosincat/vendor-model-approval/tree/main) | [PR #1](https://github.com/PaulMosincat/vendor-model-approval/pull/1) merged the original proposal |
| Expanded proposal | Paul | [proposal/approval-workflow](https://github.com/PaulMosincat/vendor-model-approval/tree/proposal/approval-workflow) | [Revision 4491edb](https://github.com/PaulMosincat/vendor-model-approval/commit/4491edb) added the tree and test matrix after PR #1 |
| Fraud rules | Mustafa | [PR #2](https://github.com/PaulMosincat/vendor-model-approval/pull/2) · `codex/week-1-fraud-definitions` | Proposed rules and three-case example |
| Combined review | Both | `integration/month-1-planning` | Includes both drafts and resolves the overlapping proposal and handoff edits |
| Wireframes | Paul | Suggested branch `design/wireframe` | Planned after rules and example batches |

**Review order** — Compare the [combined branch against main](https://github.com/PaulMosincat/vendor-model-approval/compare/main...integration/month-1-planning). Review both contributions together. After a combined merge, check PR #2 and confirm its changes landed before closing any remaining duplicate review. Keep future tasks on short branches and add separate notes under Development for simultaneous edits.

This table is a historical snapshot. Check [live branches](https://github.com/PaulMosincat/vendor-model-approval/branches/all), [pull requests](https://github.com/PaulMosincat/vendor-model-approval/pulls) and the [proposal comparison](https://github.com/PaulMosincat/vendor-model-approval/compare/main...proposal/approval-workflow) for current status. A merged pull request covers only the commits included when it merged.

## Before editing

Run these from the repository root in PowerShell.

```powershell
git status -sb
git fetch origin
git branch -avv
```

The line with the star is your current branch. Fetch updates your view of GitHub without changing the files in Obsidian. If you see edits or unfamiliar files, inspect them before switching. Save work on its intended branch and stage only files you recognize.

### Continue the existing proposal

```powershell
git switch integration/month-1-planning
git pull --ff-only
```

### Start new work after the relevant changes merge

Example for the future wireframe. Create this branch only once. For an existing branch, switch without `-c`.

```powershell
git switch main
git pull --ff-only
git switch -c design/wireframe
```

If a fast-forward fails, pause and compare the histories with your partner before proceeding.

## Share one change

1. Create or edit the relevant note on the same branch as the work. Use a separate weekly note per owner to avoid overlapping edits.
2. Link the note and issue in [Handoff](Handoff.md). Record owner, branch, checks and next action.
3. Review the exact files. For example, when only the handoff changed, run the following.

```powershell
git add -- notes/Handoff.md
git diff --cached
git commit -m "Update partner handoff"
git push -u origin HEAD
```

4. Open a pull request against `main`. Check the file list, request partner review and record the PR link. A push alone leaves main unchanged.
5. After merge, both partners switch to main and pull. Confirm the note appears in Obsidian. Link the merged PR in the next handoff and start new work from updated main.
