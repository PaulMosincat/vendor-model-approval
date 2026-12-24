# Branch guide

**Week 1** · [Paul’s proposal](Development/Week-01/Paul/Proposal.md) · [Mustafa’s fraud rules](Development/Week-01/Mustafa/Fraud%20rules.md)

[Home](Home.md) · [Handoff](Handoff.md) · [Week 1 review](Development/Week%201.md)

**Which version am I reading?** Obsidian opens the files in your local `notes` folder. Switching Git branches changes those files. A note can disappear from the vault when you switch to a branch that does not contain it. Use the GitHub links below to read another version without switching.

## Where to work

| Branch | Purpose |
| --- | --- |
| [development](https://github.com/PaulMosincat/vendor-model-approval/tree/development) | Shared work, [weekly folders](Development/README.md) and partner review |
| [main](https://github.com/PaulMosincat/vendor-model-approval/tree/main) | Reviewed milestones and the default GitHub page |
| `demo-site` | Future published demo materials when ready |
| `video` | Future scripts, storyboards, captions and links to finished video files |

The last two branches are planned. Earlier planning commits remain in the development history. Both partners' planning commits are already in development.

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
