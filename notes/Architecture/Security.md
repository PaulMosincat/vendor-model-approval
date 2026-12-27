# Merrowgate cybersecurity stack

**Weeks 9–20 · Planned controls** · [Week 8 evidence](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-08/Mustafa/README.md)

Mustafa owns security controls and their tests. Paul integrates them into Flask and the interface. Both review failures before release. Start locally using synthetic cases. No cloud account or paid service is required for the baseline. A tool on this list is a recommendation, not evidence of installation.

## Current boundary

Flask performs the comparison and saves summaries in a local SQLite file. Version checks are simulated. Existing guards include no-store responses, a content security policy and withheld metrics on version failure. The Week 8 tests check saved fields. Account ownership, 2FA, at-rest protection and firewall configuration still need evidence. Never assign old unowned history to the first registered account.

## Which tools belong where?

| Layer | Proposed tools | Job |
| --- | --- | --- |
| Source control | [Gitleaks](https://github.com/gitleaks/gitleaks), [GitHub push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) | Check commits locally and in CI. Paul verifies repository settings as owner. Never test with a real credential. |
| Server secrets | [OWASP secrets guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | Use process configuration locally and an approved secret store in staging. Flask calls any future vendor API. The browser never receives privileged keys. |
| Login | [argon2-cffi](https://argon2-cffi.readthedocs.io/en/stable/), [PyOTP](https://pyotp.readthedocs.io/en/stable/), [Flask-Limiter](https://flask-limiter.readthedocs.io/en/stable/) | Hash passwords and recovery codes. Encrypt authenticator seeds with a separately managed key. Reject reused codes and throttle login attempts. Use shared rate-limit storage before adding workers. |
| Sessions and access | [Flask security](https://flask.palletsprojects.com/en/stable/web-security/), [Flask-WTF](https://flask-wtf.readthedocs.io/en/1.2.x/csrf/), [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Use opaque session identifiers, server-side revocation, HttpOnly and SameSite cookies, Secure over HTTPS, request forgery protection and per-record permissions. |
| Storage | SQLite, file permissions, [BitLocker where available](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/), encrypted backups | Volume encryption protects an offline device. Authorization still governs a running application. Consider [Supabase row policies](https://supabase.com/docs/guides/database/postgres/row-level-security) only for shared hosting. |
| Network | [Windows Firewall](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/), [Waitress](https://flask.palletsprojects.com/en/stable/deploying/waitress/), [Caddy](https://caddyserver.com/docs/automatic-https) | Keep local development on 127.0.0.1. In staging, terminate HTTPS at the proxy. Limit inbound traffic to documented services. Never publish Flask’s development server. |
| Review and recovery | pytest, [pip-audit](https://github.com/pypa/pip-audit), GitHub Actions, [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Repeat access tests, review known dependency findings and restore backups. Keep logs free of secrets, raw transactions and individual predictions. |
| Research | [Microsoft SEAL](https://github.com/microsoft/SEAL), [cryptography](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/) | Separate encrypted arithmetic, receipt authentication and proof verification. Use supported libraries and synthetic examples. |

## Week 9 first steps

1. Inventory secret names and owners. Track placeholders only in an example file. Check ignore coverage for local variants such as .env.local and .env.production before creating them. Keep secrets out of Git, browser code, screenshots, logs and Obsidian.
2. Run a redacted history scan and record the revision and outcome. If a secret was exposed, revoke or rotate it immediately, check usage, then coordinate cleanup. Adding an ignore rule cannot remove old commits.
3. Check local binding and firewall policy. Record exceptions without changing the machine or opening a port. Keep the application private.
4. Test authentication on a disposable database. Until per-record checks land, deny shared history access and keep the service single-user. Never grant a signed-in user unrestricted access to previous runs.

## Delivery plan

| Week | Mustafa leads | Paul integrates |
| --- | --- | --- |
| [9 · Secrets and sign-in](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-09/Mustafa/README.md) | Check GitHub push protection with Paul. Scan history with redaction. Confirm loopback binding and check the active firewall profile without opening ports. | Connect login and recovery screens. Keep old unowned runs inaccessible by default. |
| [10 · Access to vendor records](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-10/Mustafa/README.md) | Implement the Week 8 roles. Deny by default on list, detail, edit and export routes. Filter dashboard totals by authorized records. | Show role-appropriate controls and handle denied requests without displaying cached data. |
| [11 · Session and approval integrity](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-11/Mustafa/README.md) | Rotate session IDs after login and privilege changes. Enforce expiry, logout and revocation on the server. | Show session expiry and keep human sign-off separate from the recommendation. |
| [12 · Data protection and recovery](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-12/Mustafa/README.md) | Restrict database and backup access to the service identity. Verify volume encryption where supported. Protect exported copies separately. | Use authorized queries for charts and downloads. Keep verification mode and data origin on each report. |
| [13 · Integrated security checks](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-13/Mustafa/README.md) | Automate role, session, CSRF, validation, secret scanning and dependency checks. Use read-only CI permissions and synthetic fixtures. | Repair integration errors and show usable recovery messages for denied or unavailable actions. |
| [14 · Network and deployment](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-14/Mustafa/README.md) | Document expected listeners. Keep the app server on loopback behind the TLS proxy. Keep SQLite private. Review host and proxy trust settings. | Package the staging configuration with placeholder names only. Provide start, health and rollback steps. |
| [15 · Account recovery and user acceptance](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-15/Mustafa/README.md) | Rehearse lost-device recovery, disabled accounts, role removal and session revocation with synthetic identities. | Run a guided user test and correct confusing sign-in and recovery instructions. |
| [16 · Release security decision](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-16/Mustafa/README.md) | Repeat repository and dependency checks on the exact release revision. Verify backup recovery, permission boundaries and deployment configuration. | Package only reviewed code and sanitized documentation. Label simulated verification accurately. |
| [17 · Encrypted scoring lab](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-17/Mustafa/README.md) | Map who holds each key. Use the supported library example with disposable synthetic inputs. Keep the decryption key on the client. | Compare decrypted arithmetic with a plaintext reference and write a short explanation of confidentiality. |
| [18 · Proof verification lab](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-18/Mustafa/README.md) | Distinguish a signed receipt from evidence of model execution. Identify the model, input batch and output that the verifier actually checks. | Keep results hidden until verification passes. Keep simulated labels for unsupported cases. |
| [19 · Scale and isolation](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-19/Mustafa/README.md) | Test simultaneous writes, workspace separation and access to filtered totals and reports with disposable users. | Measure timing and reconcile successful requests with stored runs. Surface failed writes clearly. |
| [20 · Final security assessment](https://github.com/PaulMosincat/vendor-model-approval/blob/development/notes/Development/Week-20/Mustafa/README.md) | Recheck previous blockers, local secrets, access permissions, logs, key disposal and recovery. Review every security claim against evidence. | Run the final walkthrough and distinguish deployed features from separate research exercises. |

## Evidence and sign-off

For each week, record the revision, environment, test, expected result, actual result, limitations, owner and reviewer. Use planned, implemented, verified or deferred. A passing test only establishes the behavior it exercised.
