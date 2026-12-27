# Paul · Week 14 · Deployment rehearsal

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Package a reproducible staging build. Measure response time on a fixed synthetic workload.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Network and deployment

[Cybersecurity stack](../../../Security/README.md)

Package the staging configuration with placeholder names only. Provide start, health and rollback steps.

**Joint check** · Verify the TLS certificate, expected firewall policy and local listener inventory. Only intended proxy ports are exposed. Debug mode is off. Roll back successfully or keep the app local.
