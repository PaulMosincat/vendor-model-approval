# Mustafa · Week 10 · Vendor and model registry

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Define roles, enforce record permissions on the server and validate submitted fields.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Access to vendor records

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · Flask route guards, Flask-WTF, pytest

- [ ] Implement the Week 8 roles. Deny by default on list, detail, edit and export routes. Filter dashboard totals by authorized records.
- [ ] Validate model IDs, versions and ownership on the server. Require CSRF protection on cookie-authenticated writes, including fetch requests.

**Acceptance test** · Two submitters see only their own summaries. A reviewer sees assigned records. An administrator gets no automatic case access. A missing CSRF token prevents a write.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
