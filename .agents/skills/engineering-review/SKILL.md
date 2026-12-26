---
name: engineering-review
description: Use for a focused planning, test-first implementation or review pass on a vendor approval change.
---

Read notes/Wiki/Index.md and select one question. Read only the relevant upstream guide below. If its directory is empty, run git submodule update --init --depth 1 -- tools/NAME with the matching directory name. Use the guide as reference. Skip installers, telemetry, publication and environment-specific commands.

| Question | Guide | Return |
| --- | --- | --- |
| What else could this change affect? | tools/cursor-plugins/pstack/skills/blast-radius/SKILL.md | Affected interfaces and one failure case |
| How do we implement the next behavior? | tools/matt-skills/skills/engineering/tdd/SKILL.md | One failing public behavior test, minimal fix, passing result |
| Is this diff ready? | tools/gstack/review/SKILL.md | Findings by severity with file, line and reproduction |

Follow AGENTS.md and the approved OpenSpec. For verification failures, check the response body and confirm the threshold evaluator was skipped. A matching version alone cannot approve an update. Record the test command and result in Handoff. Update the wiki only when evidence changes.
