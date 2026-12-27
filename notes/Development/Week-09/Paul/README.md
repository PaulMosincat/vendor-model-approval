# Paul · Week 9 · Accounts and 2FA

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Build account setup, sign-in, second factor, recovery and profile screens.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Secrets and sign-in

[Cybersecurity stack](../../../Security/README.md)

Connect login and recovery screens. Keep old unowned runs inaccessible by default.

**Joint check** · Use disposable accounts. Missing server secrets prevent startup in authenticated mode. Password alone, replayed codes and reused recovery codes fail. Logout invalidates access. Record redacted scan status.
