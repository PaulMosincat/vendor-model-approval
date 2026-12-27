# Week 9 · Accounts and 2FA

[All weeks](../README.md) · [Handoff](../../Handoff.md)

| Owner | Assignment |
| --- | --- |
| [Paul](Paul/README.md) | Build account setup, sign-in, second factor, recovery and profile screens. |
| [Mustafa](Mustafa/README.md) | Implement password hashing, authenticator enrollment, recovery codes, throttling and secure session setup. |

## Shared finish check

A correct password alone cannot open a protected page. Reject invalid codes and a reused recovery code. Logout ends access.

Joint approval pending. Record test results, remaining risks and the review link here.

## Security · Secrets and sign-in

[Cybersecurity stack](../../Security/README.md)

[Mustafa’s controls and tests](Mustafa/README.md) · [Paul’s integration](Paul/README.md)

Use disposable accounts. Missing server secrets prevent startup in authenticated mode. Password alone, replayed codes and reused recovery codes fail. Logout invalidates access. Record redacted scan status.
