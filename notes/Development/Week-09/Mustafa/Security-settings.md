# Week 9 · Review the protected dashboard

[Shared checks](../README.md) · [Authentication API](README.md) · [Protected entry point](../../../../secure.py) · [Acceptance test](../../../../check_access.py)

Mustafa prepared this integration for Paul to review. It connects the Week 9 account service to the Flask dashboard. It supports one local account with synthetic reviews. The public GitHub Pages build still uses browser examples. The original `app:app` remains an unauthenticated demo and must never share the protected database.

## What changes for a reviewer

1. Set up the first account with a private invitation. Scan the locally rendered QR code in an authenticator app. Store the eight recovery codes in a password manager.
2. On the next visit, enter a password and then a new authenticator code or an unused recovery code. A password alone leaves the dashboard, review submissions, history and receipt downloads locked.
3. Open **Security settings** to see the remaining code count and number of active sessions. Choose **Replace recovery codes** only if you want to invalidate the old set.
4. Enter the website password and a fresh six-digit authenticator code. Confirm the warning. A recovery code cannot authorize replacement.
5. Save all eight lines in a secure note before choosing **Done**. The list clears on departure or after ten minutes. If the response is lost, keep the authenticator and repeat with a fresh code. The server stores only hashes and cannot redisplay a set.
6. Use **Sign out** for this browser or all sessions. Recovery and replacement both revoke earlier sessions and unfinished logins. The new session stays active.

Replacement checks the signed-in identity inside the database transaction. The transaction consumes the authenticator step, replaces the hashes, revokes sessions and issues a new session together. A database error rolls these changes back. No password, QR image, personal receipt, code, key, cookie or database belongs in the review.

## Reproduce the checks

Use Python 3.12 in a fresh virtual environment at the repository root.

```sh
python -m pip install -r requirements.txt -r notes/Development/Week-09/Mustafa/requirements.txt
python -m pytest -q notes/Development/Week-09/Mustafa/test_auth.py
python -m pytest -q
```

The suite includes a separate process for the protected workspace. It generates disposable credentials and exercises all 12 synthetic comparisons. Keep the optional tools submodules uninitialized for this run.

### Optional manual review on a separate machine

Use a trusted local certificate with IP subject alternative name 127.0.0.1 and its private key outside Git. Run the following in a **new PowerShell session** with port 8000 free. Set `DEMO_CERT` and `DEMO_KEY` to those file paths first. Do not change an existing VM's configuration. A new temporary directory keeps the demo separate from previous history.

```powershell
$demo = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ("merrowgate-" + [guid]::NewGuid()))
$env:MERROWGATE_DB = Join-Path $demo.FullName 'reviews.sqlite3'
$env:MERROWGATE_ACCOUNTS = Join-Path $demo.FullName 'accounts.sqlite3'
$env:MERROWGATE_SESSION_KEY = python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
$env:MERROWGATE_SEED_KEY = python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
$env:MERROWGATE_INVITE_HASH = python -c "import getpass,hashlib; print(hashlib.sha256(getpass.getpass('New random setup code from password manager: ').encode()).hexdigest())"
python -m flask --app secure:app run --host 127.0.0.1 --port 8000 --cert $env:DEMO_CERT --key $env:DEMO_KEY --no-reload --no-debugger
```

Enter a fresh high-entropy invitation when prompted and reuse it only for first setup at [local sign-in](https://127.0.0.1:8000/login). Use a unique password of at least 15 characters. Do not bypass certificate warnings. This temporary setup is for a single review session. Stop Flask and close that shell when done. Permanent deployments need stable secrets and a dedicated review database per workspace. Never pair unrelated account and review files.

## Evidence for Paul

| Check | Expected | Observed |
| --- | --- | --- |
| Signed-out access | No private page or write | VM redirected Security settings to login and rejected anonymous replacement with 401 |
| Sign-in in a private browser | Require both factors | Mustafa confirmed Microsoft Authenticator sign-in and dashboard access |
| Card payments, T03 | Block despite a version match | Simulated verification passed. Current missed 1 and update missed 4 against a limit of 2. Both had zero false alarms |
| Debit card purchases, T01 | Approve | Mustafa reported Approve. Automated checks cover the expected counts |
| Replace codes | Invalidate old codes and sessions | Disposable tests rejected the old set, a reused code, a stale authenticator step and an older session |
| Database failure | Retain the previous set | Injected write failure rolled back. Retry succeeded |
| Narrow Edge window, 360 CSS pixels | Select all eight lines, clear the display and use one replacement | Passed with a disposable account and test clock. Seven remained |
| Personal setup | Keep the codes private | Mustafa confirmed saving eight codes. No personal recovery code was consumed for testing |

Ubuntu ran 86 tests and 89 subtests plus a separate protected workflow check before activation. The PR includes that workflow in normal discovery. The isolated Windows run passed 87 tests and 89 subtests. The browser test used a disposable local HTTPS fixture, separate from the live VM.

## Remaining review

Paul should check the screen flow, logout and blocked direct links. Confirm GitHub push protection separately. Record ownership and multi-user access are still pending. Do not invite a second user, expose the server publicly or migrate old history. Version verification remains simulated. Joint sign-off is open.
