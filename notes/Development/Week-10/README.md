# Week 10 · Vendor and model registry

[All weeks](../README.md) · [Handoff](../../Handoff.md)

| Owner | Assignment |
| --- | --- |
| [Paul](Paul/README.md) | Build vendor and model forms, version history, search and validated create, read, update and archive APIs. |
| [Mustafa](Mustafa/README.md) | Define roles, enforce record permissions on the server and validate submitted fields. |

## Shared finish check

Register two versions. Archive one without losing old reviews. A viewer cannot edit through the UI or API.

Joint approval pending. Record test results, remaining risks and the review link here.

## Security · Access to vendor records

[Cybersecurity stack](../../Security/README.md)

[Mustafa’s controls and tests](Mustafa/README.md) · [Paul’s integration](Paul/README.md)

Two submitters see only their own summaries. A reviewer sees assigned records. An administrator gets no automatic case access. A missing CSRF token prevents a write.
