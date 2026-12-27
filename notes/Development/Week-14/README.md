# Week 14 · Deployment rehearsal

[All weeks](../README.md) · [Handoff](../../Handoff.md)

| Owner | Assignment |
| --- | --- |
| [Paul](Paul/README.md) | Package a reproducible staging build. Measure response time on a fixed synthetic workload. |
| [Mustafa](Mustafa/README.md) | Review secrets, HTTPS, database access and rollback. Identify feasible proof libraries and their requirements. |

## Shared finish check

Install on a clean machine, restore history and rehearse rollback. Keep the service local if deployment checks fail.

Joint approval pending. Record test results, remaining risks and the review link here.

## Security · Network and deployment

[Cybersecurity stack](../../Security/README.md)

[Mustafa’s controls and tests](Mustafa/README.md) · [Paul’s integration](Paul/README.md)

Verify the TLS certificate, expected firewall policy and local listener inventory. Only intended proxy ports are exposed. Debug mode is off. Roll back successfully or keep the app local.
