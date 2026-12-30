# Mustafa · Week 9 · Accounts and two-factor sign-in

[Authentication API](auth_service.py) · [Tests](test_auth.py) · [Dependencies](requirements.txt) · [Paul’s integration](../Paul/README.md) · [Security plan](../../../Security/README.md)

**A correct password opens a five-minute challenge.** The server grants access to the profile only after it accepts an authenticator code or an unused recovery code. Logout removes the server record, so replaying a copied cookie fails.

[Security settings and Ubuntu evidence](Security-settings.md) · [Review the protected dashboard](../../../../secure.py)

Use the protected entry point with disposable data for integration. The standalone factory below exercises only the API. Do not expose either demo publicly.

## Repeat the checks

From the repository root in a local virtual environment:

```powershell
python -m pip install -r notes/Development/Week-09/Mustafa/requirements.txt
python -m pytest -q notes/Development/Week-09/Mustafa/test_auth.py
python -m pytest -q
```

The tests supply random process keys, temporary databases and a controlled clock. They need no real credentials, phone or network service.

## Start an isolated demo

Use synthetic accounts only. The commands below generate temporary keys in the current PowerShell process without printing them. Start with a new disposable database. Keep the process keys for restarts of that database. Losing the seed key prevents future verification. Never put keys, enrollment URIs, cookies or recovery codes into Git, logs or screenshots.

```powershell
Set-Location notes/Development/Week-09/Mustafa
$env:MERROWGATE_SESSION_KEY = python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
$env:MERROWGATE_SEED_KEY = python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
$env:DEMO_ACCOUNTS = Join-Path $env:TEMP ("merrowgate-" + [guid]::NewGuid() + ".sqlite3")
python -c "import os; from auth_service import create_app; create_app(os.environ['DEMO_ACCOUNTS']).run(host='127.0.0.1', port=5443, ssl_context='adhoc', debug=False, use_reloader=False)"
```

The temporary certificate is for local development. Use a trusted local certificate for browser integration. Do not disable certificate verification. Without an explicit database path, the factory uses a separate account file at `~/.merrowgate/accounts.sqlite3`. Use independent, stable, base64-encoded 32-byte keys from server configuration for a persistent installation.

## Interface for Paul

Keep pages and the API on the same HTTPS origin. Every authentication POST needs a JSON object, the browser’s matching Origin and the header `X-Merrowgate: 1`. Keep cross-origin access disabled. The host allowlist is localhost and 127.0.0.1. The protected dashboard accepts only 127.0.0.1 on port 8000. Its review submission requires the matching Origin and a full session.

| Route | Input | Successful result |
| --- | --- | --- |
| POST /auth/enroll | username, password and an invitation for the protected dashboard | Pending cookie and provisioning_uri. Render the QR locally. Never send it to a third-party renderer. |
| POST /auth/confirm | code from the authenticator | Activate the account, rotate the cookie and display eight recovery_codes once. |
| POST /auth/login | username, password and an invitation for the protected dashboard | Pending cookie and next = second_factor. No protected access. |
| POST /auth/verify | code as a string, including leading zeros | Accept a fresh TOTP or one unused recovery code after the password. Rotate to a full session. |
| GET /auth/profile | Full session cookie | Authenticated username only. |
| GET /auth/security | Full session | Counts of active sessions and unused recovery codes. |
| POST /auth/recovery/replace | Full session, password, fresh authenticator code and confirm set to true | Eight new codes once. Old codes, sessions and challenges are revoked. |
| POST /auth/logout | Empty JSON object | Invalidate the current ticket and expire the cookie. |
| POST /auth/logout-all | Empty JSON object, fully signed in | End every session for the signed-in account, including this browser. Cancel pending sign-ins too. |

### If a reviewer loses a device

A successful recovery code signs out all older browsers and cancels unfinished logins for that account. Only the new recovery session remains. An invalid code leaves existing sessions alone. The server consumes the code, removes old tickets and issues the new ticket in one database transaction.

A signed-in reviewer can also choose to sign out everywhere without spending a recovery code. The server identifies the account from the session and ignores any supplied username. See [OWASP session guidance](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) on remote session termination. Signing out does not change a password or replace a lost authenticator.

Register protected routes on the factory app. Place `@app.extensions["merrowgate_require_login"]` immediately below the route decorator. Read the verified identity from `flask.g.username`. Authorize each record separately. A username alone does not establish ownership of old local reviews. Keep those reviews isolated by default.

## Controls and trade-offs

- Passwords are 15–256 characters. Argon2id hashes passwords and each random recovery code separately. The recovery slot identifies a hash, never a user. Codes replace the second factor only.
- PyOTP uses six digits and 30-second periods with one adjacent step allowed in either direction. SQLite records the last accepted step. The enrollment code is consumed too. A Fernet key separate from the session key protects each account-bound seed. Missing, malformed or identical server keys stop startup. A wrong seed key cannot open an existing store.
- SQLite write transactions serialize verification and recovery-code use. Five attempts per account per endpoint per five minutes, including successes. Verification and recovery share one budget. Login and enrollment also share a 40-attempt address cap. HTTP 429 includes Retry-After. Limits persist across restarts. This local design avoids an additional limiter service. Shared deployments need separate capacity and proxy review.
- The host-only Secure, HttpOnly, SameSite=Strict cookie holds a random identifier. Only a keyed digest is stored server-side. Idle limit 15 minutes, absolute limit eight hours. Challenges expire after five minutes. No-store responses and same-origin POST checks apply throughout.
- The component does not implement account ownership migration, role management, password reset, lost-device replacement or production hosting. Enrollment reports an unavailable name. Review enrollment privacy and abuse controls before opening registration beyond this demo.

## Earlier standalone test record

Base revision `00b03a3` plus this folder on Windows, Python 3.12.14 and Flask 3.1.3. **The full repository suite passed 78 tests and 89 subtests**, including 14 authentication cases.

| Expected behavior | Observed |
| --- | --- |
| Missing secrets stop startup | Missing, malformed, identical and wrong seed keys rejected |
| Password alone cannot open a protected route | Profile and partner example returned 401 until factor verification |
| Wrong, expired or replayed evidence fails | Invalid codes, enrollment replay, expired challenges and reused TOTP rejected |
| A recovery code works once | Two simultaneous requests produced one 200 and one 401. Reuse after restart failed. |
| Repeated guesses slow down | Account, address and second-factor limits returned 429. Password throttle survived restart and expired on schedule. |
| Logout and timeouts end access | Copied cookie failed after logout. Idle and absolute deadlines enforced. |
| Recovery and sign-out everywhere isolate accounts | Both actions canceled older sessions and pending sign-ins across app instances. Another reviewer stayed signed in. Password alone could not trigger global sign-out. |
| Local transport stays restricted | Test socket bound to 127.0.0.1. HTTP and missing or cross-origin POST headers rejected. Public Windows firewall profile was enabled. No settings changed. |

**Secret scan** · Gitleaks 8.30.1, `gitleaks git --redact=100 --no-banner .` on a full temporary development clone at e0d2cfe. No findings across 68 commits. No credentials or scan dumps saved in this folder.

**Pending** · Paul should confirm repository push protection in GitHub settings and review the protected screens. Joint sign-off remains open. The local OpenSpec CLI was unavailable.
