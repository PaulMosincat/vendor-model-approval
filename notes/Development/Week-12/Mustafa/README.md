# Mustafa · Week 12 · Analytics and reports

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Check data retention, storage permissions, report access, redaction and backups.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Data protection and recovery

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · SQLite, Windows file permissions, encrypted storage, sqlite3 backup

- [ ] Restrict database and backup access to the service identity. Verify volume encryption where supported. Protect exported copies separately.
- [ ] Back up a disposable database consistently. Restore into an isolated folder. Check report authorization and remove unnecessary fields.

**Acceptance test** · Restore the same run IDs and recommendations. A failed version has no saved metrics. A different account cannot retrieve the export. Record any encryption gap.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
