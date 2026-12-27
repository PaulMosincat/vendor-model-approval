# Weekly development workflow

Start with **Run Week NN using the weekly workflow.** Name any external reviewers you authorize for the run. Use the existing development branch. This is an agent procedure, with no background jobs or automatic API calls.

1. **Scope.** Read only that week's README, [acceptance checks](Capabilities.md), [handoff](../Handoff.md) and relevant [OpenSpec](../../openspec/changes/vendor-approval-workflow/proposal.md). Check git status. Map each requirement to an observable outcome and test. Resolve policy conflicts before changing behavior.
2. **Assign.** Use one owner per file. Paul owns the interface, Mustafa owns the decision rules, and the manager integrates shared contracts. Parallelize only independent tasks when authorized. For a small fix, use one developer. Give each worker the brief below.
3. **Choose one guide per question.** Follow the [engineering skill](../../.agents/skills/engineering-review/SKILL.md) for pstack impact checks, Matt Pocock test-first changes or gstack review. Use Impeccable for interface clarity. Query Graphify only when dependencies are unclear.
4. **Verify.** Reproduce a gap before fixing it. Run focused checks, then python -m pytest -q and openspec validate vendor-approval-workflow --strict. Run the browser checks for UI work. Compare observed output to the policy, including failure paths. Keep one independent reviewer read-only.
5. **Close.** Save evidence in the week folder, link partner contributions and update Handoff. Update the [wiki](../Wiki/Index.md) only for durable findings. Report actual tools, skipped checks and blockers. Leave joint approval pending until both owners agree.

## Worker brief

> Week __. Your one question is __. Read __. Edit only __ or stay read-only. Expected result __. Run __. Return changed paths, command, observed result and one unresolved risk in under 120 words. No publishing.

For an authorized Antigravity Swarm run, split two independent edge cases between workers. For Claude, send one focused review question with a synthetic example. Skip duplicate reviews and paid fallbacks. If access is unavailable, record it and use local checks. The manager resolves discrepancies against the agreed requirements.

## Browser checks

Use local Chrome and Node with playwright-core and axe-core available to Node. Start python -m flask --app app run --port 5055 in one terminal. Use a temporary MERROWGATE_DB file for the Flask process so checks do not add runs to personal history. In a second terminal run node tests/review.cjs. Set WEEK7_EVIDENCE to a temporary folder to regenerate the five result captures. Automated checks cover selected states. Manual screen reader testing is separate.

## First-time reviewer check

For every new page, ask someone unfamiliar with it to explain what the page does, what each unfamiliar field means and what action comes next. Record where they hesitate. Check keyboard access and a narrow screen. For walkthroughs start at /about. Follow PRODUCT.md for accurate data and verification labels on current and historical runs.
