# Mustafa · Week 19 · Scale and isolation

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Test role isolation across workspaces, resource limits and audit completeness.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Scale and isolation

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · Concurrent integration tests, SQLite or optional PostgreSQL

- [ ] Test simultaneous writes, workspace separation and access to filtered totals and reports with disposable users.
- [ ] If Supabase is trialed, review row policies and privileged server credentials. Keep the offline path working.

**Acceptance test** · Concurrent runs remain distinct. No account sees another workspace’s results. Report peak memory, errors and unsupported paths.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
