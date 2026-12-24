# Branch guide

[Home](Home.md) · [Handoff](Handoff.md) · [Week 1 review](Development/Week%201.md)

**Which version am I reading?** Obsidian opens the files in your local `notes` folder. Switching Git branches changes those files. A note can disappear from the vault when you switch to a branch that does not contain it. Use the GitHub links below to read another version without switching.

## Where to work

| Branch | Purpose |
| --- | --- |
| [development](https://github.com/PaulMosincat/vendor-model-approval/tree/development) | Shared work, [weekly folders](Development/README.md) and partner review |
| [main](https://github.com/PaulMosincat/vendor-model-approval/tree/main) | Reviewed milestones and the default GitHub page |
| `demo-site` | Future published demo materials when ready |
| `video` | Future scripts, storyboards, captions and links to finished video files |

The last two branches are planned. The earlier proposal, fraud and integration branches are preserved for review history. Both partners' planning commits are already in development.

## Open the shared workspace

Save current work first. Check for local changes before switching. From the repository root run

```powershell
git status -sb
git fetch origin
git switch development
git pull --ff-only
```

In Obsidian, open Home → All 16 weeks → your name beside the week. Each person updates their own folder. Keep one application codebase and link its commits from the weekly notes.

## Share a milestone

1. Review your changes and stage only your own files. Pull before pushing. If Git reports a conflict, review it together.
2. For changes that need independent review before combining, use a short task branch based on development and target development in the pull request.
3. Compare [development against main](https://github.com/PaulMosincat/vendor-model-approval/compare/main...development) at the milestone. Record both partners' checks and request review before merging.
4. After merge, update the handoff and continue on development. Confirm the earlier PR #2 work was included before closing any duplicate review.

## Week 1 snapshot

| Work | Owner | Where to look | State at the time of this note |
| --- | --- | --- | --- |
| Shared baseline | Both | [main](https://github.com/PaulMosincat/vendor-model-approval/tree/main) | [PR #1](https://github.com/PaulMosincat/vendor-model-approval/pull/1) merged the original proposal |
| Expanded proposal | Paul | [proposal/approval-workflow](https://github.com/PaulMosincat/vendor-model-approval/tree/proposal/approval-workflow) | [Revision 4491edb](https://github.com/PaulMosincat/vendor-model-approval/commit/4491edb) added the tree and test matrix after PR #1 |
| Fraud rules | Mustafa | [PR #2](https://github.com/PaulMosincat/vendor-model-approval/pull/2) · `codex/week-1-fraud-definitions` | Proposed rules and three-case example |
| Combined review | Both | `integration/month-1-planning` | Includes both drafts and resolves the overlapping proposal and handoff edits |
| Wireframes | Paul | [Week 3](Development/Week-03/README.md) | Planned after rules and example batches |
