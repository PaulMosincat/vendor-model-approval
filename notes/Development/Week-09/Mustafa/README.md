# Mustafa · Week 9 · Accounts and 2FA

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Implement password hashing, authenticator enrollment, recovery codes, throttling and secure session setup.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Secrets and sign-in

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · Gitleaks, Windows Firewall, argon2-cffi, PyOTP, Flask-Limiter

- [ ] Check GitHub push protection with Paul. Scan history with redaction. Confirm loopback binding and check the active firewall profile without opening ports.
- [ ] Keep secrets server-side. Implement password hashing, 2FA enrollment, protected TOTP seeds, single-use recovery codes and throttling. Start a full session only after both factors.

**Acceptance test** · Use disposable accounts. Missing server secrets prevent startup in authenticated mode. Password alone, replayed codes and reused recovery codes fail. Logout invalidates access. Record redacted scan status.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
