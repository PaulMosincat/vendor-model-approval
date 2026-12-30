# Mustafa · Week 10 · Vendor and model registry

[Shared finish check](../README.md) · [Workflow](../../Workflow.md) · [Cybersecurity stack](../../../Security/README.md)

Define roles, enforce record permissions on the server and validate submitted fields.

**Status** — [Flask registry](registry.py) tested in isolation and with Week 9 login. Dashboard integration and partner review are pending.

## Who can see or change a record?

| Role | Records visible in lists, totals and detail | Allowed actions |
| --- | --- | --- |
| Submitter | Own versions under a vendor they own | Register a version, rename its label, archive it or export its summary |
| Reviewer | Assigned versions submitted by someone else | Read and export the summary |
| Viewer | Assigned versions submitted by someone else | Read only |
| Administrator | None, even with an assignment | No registry actions |

Unrecognized accounts have no access. The viewer rule and summary exports are proposed defaults for Paul to review. No role can approve a release here. An archive keeps the version ID and prevents further edits.

## Connect the forms

Use a dedicated SQLite file outside the web root. Set a persistent private Flask SECRET_KEY and SESSION_COOKIE_SECURE=True. After Week 9 installs its login guard, call `install_registry(app, database, origin)` once during startup. Use the exact HTTPS origin without a trailing slash. Keep cross-origin access disabled and bound request sizes before JSON parsing.

Provision members, vendor owners and version assignments through trusted server administration. See the synthetic setup in [test_registry.py](test_registry.py). Use stable unique usernames and do not reassign them. The browser cannot grant roles or change ownership. Existing review history needs an explicit ownership mapping before it can be included.

1. Read `GET /registry?q=cards`. Use the returned records, active count and total for the same filtered view. Read a version with `GET /registry/1` or download its summary from `GET /registry/1/export`.
2. After two-factor login, fetch `GET /registry/csrf` from the same origin. Send its token in `X-CSRFToken` with `X-Merrowgate: 1` and `Content-Type: application/json` on every POST. Use same-origin fetch for forms. Refresh the token after 15 minutes or a new login.
3. POST to `/registry` with exactly `{"vendor_id":"north","model_id":"fraud","version":"v1","label":"Cards"}`. IDs accept up to 64 ASCII letters, digits, underscores or hyphens and start with a letter or digit. Versions allow up to 32 letters or digits with single dot, underscore or hyphen separators. Labels must be printable and nonblank, up to 120 characters. Render them as text.
4. POST only the label to `/registry/1/edit` or an empty JSON object to `/registry/1/archive`. Hide unauthorized controls in the UI. The API checks permissions independently.

## Repeat the checks

From the repository root in a fresh Python 3.12 virtual environment with Week 9 present, run

```sh
python -m pip install -r notes/Development/Week-10/Mustafa/requirements.txt
python -m pytest -q notes/Development/Week-10/Mustafa
python -m pytest -q
```

Tested against [Paul’s development commit](https://github.com/PaulMosincat/vendor-model-approval/commit/0245e4615cee4ce47270c54970629c966604ba23) with this folder overlaid in a temporary copy. **27 Week 10 tests passed. The full suite passed 109 tests and 89 subtests.** Tests used disposable accounts and databases.

| Expected behavior | Observed |
| --- | --- |
| Each submitter sees one summary | Each saw only their own ID. Searching for the other vendor returned zero. |
| Permissions apply to direct requests | Viewer edits failed. The administrator received 403. Removing an assignment immediately removed access. |
| Invalid writes leave data intact | Forged owner and duplicate fields returned 400. Missing, expired and previous-login tokens returned 403. |
| Only a full login unlocks access | [Week 9 integration test](test_login_boundary.py) received 401 before confirmation and after logout. Creation returned 201 after confirmation with a token. |
| Archiving keeps history | A synthetic review still pointed to archived v1 while v2 stayed active. |

**Remaining joint check** — Connect Paul’s forms, scope the existing saved-review queries, confirm a viewer cannot edit in the browser and repeat the archive check with the actual review database. Link the partner review when available.
