# Vendor Model Approval

Read README.md for the product goal. For a feature or behavior change, use an OpenSpec proposal to document the expected behavior and acceptance checks before implementation. For a small fix, the GitHub issue and a focused test are enough.

- Keep one workstream per pull request. Reuse the issue or OpenSpec change for handoff context.
- Use synthetic cases. Label the model-version check as simulated in the UI and reports.
- Preserve the order of operations. A failed verification blocks score display and threshold evaluation. A passed verification still requires a separate approval decision.
- Run `python -m pytest -q` before reporting completion. Include the exact command, result, and any blocker in the handoff.

## Shared updates
Use notes/Handoff.md for short partner updates. Include the goal, what changed, the verification result, and the next action. Link the GitHub issue or OpenSpec proposal. Preserve exact commands and results when relevant.

## Graphify and Caveman
Use Graphify on demand for questions that span several files. Treat the graph as a navigation aid and verify decisions against the source. Use the Caveman skill when a concise summary would help. Keep partner-facing updates readable and retain the details needed to reproduce results.

## Optional local tools

Read notes/Tools.md when a task needs captions or a local coding fallback. The upstream sources are pinned in tools/whisper and tools/opencode. Load only the submodule needed for the task and use existing local installations when available. Run Whisper locally for captions. Use OpenCode with a local Ollama model for a separate coding session, then review its diff and run the relevant tests. A Codex usage limit requires starting that separate session. Keep upstream tool source changes out of ordinary project work.

For a focused impact, TDD or diff review, see .agents/skills/engineering-review/SKILL.md. Use one guide per question.

When asked to run a development week, follow notes/Development/Workflow.md. Use only the guides relevant to each assignment.
