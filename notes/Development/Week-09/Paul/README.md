# Paul · Week 9 · Account screens and integration

[Combined report](../README.md) · [Repeatable walkthrough](../../../../openspec/changes/reviewer-sign-in/walkthrough.md)

- [x] Connect setup, sign-in, second factor, profile, security settings and logout to the protected workspace.
- [x] Verify a reviewer can save a comparison and loses access after logout. Chrome also rejected a reused recovery code.
- [ ] Complete manual screen-reader and partner review.

The public sign-in guide accepts no credentials. Real sign-in requires the protected Flask service.

[Security checks](../../../Security/README.md) · [Workflow](../../Workflow.md)

Keep unowned demo reviews outside the protected workspace. Missing server secrets must prevent authenticated startup. Attach the partner review and redacted scan result before sign-off.
