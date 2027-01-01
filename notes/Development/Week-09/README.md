# Week 9 · Who can open a saved review?

[Week 8](../Week-08/README.md) · [Paul](Paul/README.md) · [Mustafa](Mustafa/README.md) · [Week 10](../Week-10/README.md)

**Local integration tested · Joint approval pending · Hosted sign-in deferred**

In Week 8 a reviewer could save a comparison and reopen it later. That raised a question for a shared computer. What stops the next person from opening the previous reviewer’s saved link? In the protected Flask workspace, the server checks the session and the account that owns the review on each request. A password alone leaves the desk locked.

## What each partner delivered

| Owner | Contribution | How to check it |
| --- | --- | --- |
| Paul · Product and Engineering | Connected invitation setup, sign-in, the second-factor challenge, recovery, profile and security screens to the review desk. Added navigation, sign-out and browser checks. | [Account screens](../../../templates/account.html) · [Chrome tests](../../../tests/signin.cjs) |
| Mustafa · Security and Policy | Built the authentication service, password checks, authenticator enrollment, single-use recovery codes, throttling and session controls. Added the security settings work integrated this week. | [Service](Mustafa/auth_service.py) · [Security tests](Mustafa/test_auth.py) |
| Combined | Connected authentication to saved reviews, receipts and account-specific storage. Tested loss of access after logout and code replacement. | [Integration commit](https://github.com/PaulMosincat/vendor-model-approval/commit/991b617b579e9bb5ab799bc5fc0515815d751af5) · [Workspace tests](../../../tests/test_protected_workspace.py) |

## How the protected workspace works

1. **Enroll.** An invited reviewer sets a password, scans a QR code and confirms a six-digit authenticator code. The reviewer saves eight recovery codes privately.
2. **Authenticate.** A valid password starts a five-minute challenge. A fresh authenticator code or an unused recovery code completes sign-in.
3. **Review.** Flask checks access before returning a saved result or receipt. Each account has separate SQLite review storage. The model version check remains simulated. A version mismatch still hides scores.
4. **Recover or sign out.** Replacing recovery codes requires the password, a fresh authenticator code and confirmation. Replacement invalidates the old set and ends other sessions. Logout ends access to protected links.

## What we verified

| Check | Observed outcome |
| --- | --- |
| Password alone, invalid or replayed second factor | Protected workspace stayed locked. |
| Recovery and replacement | A fresh code worked once. Reuse failed. Replacement codes worked. |
| Session and review access | Revoked sessions lost access to saved reviews and receipts. Repeated failures triggered throttling. |
| Browser accessibility | Keyboard flow and automated axe checks at 320 px passed. Manual screen-reader testing remains open. |

From the repository root, `python -m pytest -q` passed 89 tests and 89 subtests. `python -m tests.signin_browser` passed enrollment, authenticator sign-in, replacement, reviews, logout, recovery and reuse denial. Both `openspec validate reviewer-sign-in --strict` and `openspec validate vendor-approval-workflow --strict` passed.

## Try it together

Follow the [isolated HTTPS walkthrough](../../../openspec/changes/reviewer-sign-in/walkthrough.md) using disposable accounts and artificial cases. Save a review, sign out and try the same link. Then test recovery twice with the same code. Record the outcomes without screenshots of invitations, QR codes or recovery codes.

The [public sign-in guide](https://paulmosincat.github.io/vendor-model-approval/signin.html) explains these steps without collecting credentials. GitHub Pages still uses browser-local example history. Hosting for the protected Flask application is undecided. Keep server keys outside Git and the local test launcher off the public internet.

## Before joint approval

- [ ] Paul and Mustafa repeat the walkthrough and record their decisions.
- [ ] Check the flow with a screen reader and confirm repository push protection. Verify a current redacted secret scan separately from the functional tests.
- [ ] Record remaining risks and sign-off in the shared handoff.

Week 10 will use the signed-in identity to decide who can view, edit and archive vendor model versions. Week 9 account separation alone does not establish those permissions.

[OpenSpec proposal](../../../openspec/changes/reviewer-sign-in/proposal.md) · [Security plan](../../Security/README.md) · [Handoff](../../Handoff.md)
