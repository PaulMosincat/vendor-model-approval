# Mustafa · Week 17 · Encrypted scoring lab

[Shared finish check](../README.md) · [Workflow](../../Workflow.md)

Draw the client and vendor boundary. Confirm the decryption key stays with the client and inspect sanitized outputs.

- [ ] Link the working change and repeatable test.
- [ ] Record expected and observed results, including a failure case.
- [ ] Link partner review.

## Security · Encrypted scoring lab

[Cybersecurity stack](../../../Security/README.md)

**Tools to evaluate** · Microsoft SEAL examples, isolated local client and evaluator

- [ ] Map who holds each key. Use the supported library example with disposable synthetic inputs. Keep the decryption key on the client.
- [ ] Review the evaluator interface and logs for plaintext records and keys. Document what the evaluator can still observe.

**Acceptance test** · The evaluator receives no secret key. Client and reference outputs agree on the fixed examples. Keep the experiment separate from the app.

Record the commit, command or manual steps, expected and observed outcomes, sanitized evidence and any remaining risk. Keep credentials and raw scan output out of the vault.
