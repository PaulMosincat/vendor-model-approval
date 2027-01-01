# Run the Week 9 protected desk

[Proposal](proposal.md) · [Flask tests](../../../tests/test_protected_workspace.py) · [Browser checks](../../../tests/signin.cjs)

## Disposable local walkthrough

From the repository root in PowerShell with Python, Chrome and Node installed, run the following.

~~~powershell
python -m pip install -r notes/Development/Week-09/Mustafa/requirements.txt
npm install --prefix "$env:TEMP\mg-week9-node" playwright-core axe-core --no-audit --no-fund
$env:NODE_PATH="$env:TEMP\mg-week9-node\node_modules"
python -m tests.signin_browser --manual
~~~

Use the isolated Chrome window at https://localhost:8000/signup. Playwright verifies HTTPS through Node, which trusts the temporary localhost certificate in that subprocess. No machine trust settings change. Other windows may show certificate warnings. Do not bypass them.

The launcher binds to loopback, generates a random invitation and fills it into the setup form. It uses temporary keys and disposable SQLite files. Close the review window to stop the launcher and discard the test workspace. Keep the window private and avoid screenshots.

1. Create one disposable account with a unique test password. Scan the QR with an authenticator, confirm a six-digit code and save the eight recovery codes privately.
2. Open About and try a review. Open its saved URL and sign out from Profile. Reopening the URL should require sign-in.
3. Enter your password. An already used authenticator number should fail. Wait for a fresh number or use one recovery code. Reuse should fail.
4. In Profile, open Security settings. Check the remaining code and active session counts. Replacement requires a password, an unused authenticator number and explicit confirmation. Save the new set. Old codes and other sessions should stop working.

## Entry points

Use secure:app with a trusted local HTTPS certificate for an independently configured workspace. Set the variables listed in [.env.example](../../../.env.example) outside Git. Generate independent 32-byte random keys encoded as URL-safe base64 and a random invitation of at least 128 bits. Configure the lowercase SHA-256 hex digest of that invitation. Keep the original private. Use a fresh MERROWGATE_ACCOUNTS path. Its adjacent .reviews folder holds private review files. MERROWGATE_DB belongs to the separate legacy demo.

With no account configuration, app:app still runs the unauthenticated synthetic demo. Static Pages remains separate. Do not expose these local entry points publicly.

## Automated checks

~~~powershell
python -m pytest -q notes/Development/Week-09/Mustafa/test_auth.py tests/test_signin.py tests/test_protected_workspace.py
python -m pytest -q
python -m tests.signin_browser
openspec validate reviewer-sign-in --strict
openspec validate vendor-approval-workflow --strict
~~~

For the existing browser regression check, start a separate clean shell with account settings unset, set MERROWGATE_DB to a new disposable path and run python -m flask --app app run --port 5055 --no-reload. Run node tests/review.cjs in the Node-enabled shell.
