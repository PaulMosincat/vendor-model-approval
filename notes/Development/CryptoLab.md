# How can the bank trust a result?

Use a test directory and synthetic data. The lab never reads the dashboard database. Draw three boxes for the bank, vendor and reviewer. Each week, label who holds a key, who sees the data and what the reviewer can actually verify.

## First exercise · Ten minutes

Run `python notes/Development/Week-17/Paul/receipt_lab.py` from the repository root. No packages or account required.

1. Read the receipt in [the script](Week-17/Paul/receipt_lab.py). Predict what happens if Block becomes Approve.
2. Run it. The original passes. Changing the decision or using a different key fails.
3. Explain why the text remains readable. A message authentication code lets two holders of a shared secret check the message. Either holder can create a tag. The tag cannot identify which model ran. See [Python HMAC](https://docs.python.org/3/library/hmac.html).
4. Change the exercise to replace the batch ID instead. Predict and check the result. Keep the key temporary and never log it.

## Week 17 · Who can see the input?

Plaintext is the readable value. Ciphertext is its encrypted representation. Start with the [Microsoft SEAL integer example](https://github.com/microsoft/SEAL/blob/main/native/examples/1_bfv_basics.cpp). Follow the library example with its supported parameters. Have the client encrypt 3, the evaluator compute twice the value plus 1, and the client decrypt. Expect 7. Repeat for 0 and 5. Compare against the plain calculation before attempting a small classifier. Record setup time separately. This experiment alone provides no evidence that the vendor followed the requested computation.

## Week 18 · What does the evidence prove?

Try [Ed25519 signing and verification](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/) with temporary keys in a separate virtual environment. Only the signer needs the private key. Verify the exact receipt bytes with the public key. A signed statement can still describe the wrong computation.

Read the [project proposal](../../openspec/changes/vendor-approval-workflow/proposal.md). For a supported computation proof, write down the expected model identifier, batch commitment and encrypted result. Run the published valid example. Change one expected input at a time and require rejection before decryption. If no compatible verifier exists, record the gap and leave the feature off. Never present a signature as proof of inference.

## Week 19 · What does it cost?

Use the same synthetic inputs for both paths. Start with 1, 8 and 32 records where supported. Repeat each three times. Record device, library version, setup, scoring, proving, verification, decryption, peak memory and output agreement. Mark unsupported steps unavailable. Compare stored run counts with successful submissions.

## Week 20 · What can we claim?

Show one valid result and one rejected result. Ask a reviewer to explain the difference between privacy, message authentication and computation verification. Record misunderstandings, limitations and the release decision for each feature. Keep the existing simulation label unless a working end-to-end path has separate review evidence.
