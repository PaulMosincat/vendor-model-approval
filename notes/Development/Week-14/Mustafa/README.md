# Mustafa · Week 14 · Deployment rehearsal

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Review secrets, HTTPS, database access and rollback. Identify feasible proof libraries and their requirements.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Network and deployment

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · Windows Firewall or host firewall, Waitress, Caddy

- [ ] Document expected listeners. Keep the app server on loopback behind the TLS proxy. Keep SQLite private. Review host and proxy trust settings.
- [ ] Configure HTTPS and secure cookies in isolated staging. Test rollback and secret rotation before considering external access.

**Acceptance test** · Verify the TLS certificate, expected firewall policy and local listener inventory. Only intended proxy ports are exposed. Debug mode is off. Roll back successfully or keep the app local.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
