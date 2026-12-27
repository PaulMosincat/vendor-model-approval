# Mustafa · Week 11 · Approval center

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Enforce separation of duties, session expiry and policy ownership. Record changes as audit events.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Session and approval integrity

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · Server-side sessions, SQLite audit events, Python logging

- [ ] Rotate session IDs after login and privilege changes. Enforce expiry, logout and revocation on the server.
- [ ] Prevent self-approval and vendor policy overrides. Record actor ID, UTC time, run ID, policy version and decision in the same transaction as the change.

**Acceptance test** · An expired session cannot approve. A submitter cannot sign off their own change. Simulated audit failure rolls back the action.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
