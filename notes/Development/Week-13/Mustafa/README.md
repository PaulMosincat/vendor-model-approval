# Mustafa · Week 13 · Platform integration

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Review session, input, CSRF and authorization controls. Recheck repaired defects.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Integrated security checks

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · pytest, Playwright, axe-core, pip-audit, GitHub Actions

- [ ] Automate role, session, CSRF, validation, secret scanning and dependency checks. Use read-only CI permissions and synthetic fixtures.
- [ ] Review errors and logs for credentials, private transaction data and debug traces. Assign findings to an owner and retest fixes.

**Acceptance test** · Run CI from a clean checkout without private credentials. Record actual results, accepted risks and remaining blockers. Automated accessibility checks still need manual review.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
