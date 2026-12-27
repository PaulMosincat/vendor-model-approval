# Vendor Model Approval · Team notebook

[Merrowgate audience, SWOT and interview guide](Research/Merrowgate%20SWOT.md)

[Cybersecurity stack · Weeks 9–20](Security/README.md)

**Current status** · [Weeks 1–5 complete](Development/Progress.md) · [Week 5 joint review](Development/Week-05/README.md) · [Week 6 assignments](Development/Week-06/README.md)

**Week 1** · [Paul’s proposal](Development/Week-01/Paul/Proposal.md) · [Mustafa’s fraud rules](Development/Week-01/Mustafa/Fraud%20rules.md)

**[All 20 weeks](Development/README.md)** · [Paul · Week 1](Development/Week-01/Paul/README.md) · [Mustafa · Week 1](Development/Week-01/Mustafa/README.md)

[Month 1 planning board](Board.md) · [Branch guide](Branches.md) · [Week 1 review](Development/Week%201.md) · [Start here](Start%20Here.md) · [Handoff](Handoff.md) · [Tools](Tools.md) · [Four-month roadmap](https://github.com/PaulMosincat/vendor-model-approval#four-month-roadmap)

[Download Obsidian](https://obsidian.md/download), choose **Open folder as vault** and select the repository's `notes` folder. Each partner opens their own clone. No extra plugins required.

## Where do I start today?

1. Check the [handoff](Handoff.md) for your next action.
2. Open the [branch guide](Branches.md) before editing. Obsidian shows files from the branch checked out on this computer.
3. Use the [Week 1 review](Development/Week%201.md) to connect the proposal, screen sketches and test notes.

## What are we testing?

Paul owns the interface and simulated version check. Mustafa owns scoring, approval rules and reports. The demo compares version strings. It cannot prove which model ran.

| Simulated version check | Bank rule | Outcome |
| --- | --- | --- |
| Wrong version | Skip evaluation | Block and hide scores |
| Matches | Evidence incomplete | Review |
| Matches | Within limit, but misses or false alarms rise | Review |
| Matches | Within limit, neither count rises | Approve |
| Matches | Too many missed fraud cases | Block and explain why |

## Create a note

Pull the latest changes. Duplicate a template in its folder and rename the copy, for example `2027-01-08 - Wrong version test.md`. Link the relevant GitHub issue or OpenSpec proposal.

- [Research · Paper](Research/Paper%20template.md)
- [Architecture · Component](Architecture/Component%20template.md)
- [Security · Risk](Security/Risk%20template.md)
- [Development · Weekly update](Development/Weekly%20update%20template.md)
- [Meeting Notes · Meeting](Meeting%20Notes/Meeting%20template.md)
- [Decisions · Decision](Decisions/Decision%20template.md)
- [Testing · Test run](Testing/Test%20run%20template.md)
- [Presentation · Demo scene](Presentation/Demo%20scene%20template.md)

## Share your work

Update [Handoff](Handoff.md) with the next action. Review the diff, commit the relevant Markdown files on your branch, push and open a pull request. Saving in Obsidian alone keeps the edit local. After merge, your partner pulls main.

This repository is public. Use synthetic cases only. Keep credentials, private meeting details and unredacted screenshots out of the vault.

[Approval desk knowledge base](Wiki/Index.md) - decisions, evidence and open checks.
