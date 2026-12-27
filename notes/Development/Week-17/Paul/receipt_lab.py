"""Local message authentication exercise. No database or network."""
import hmac
import secrets


def verify(key, message, tag):
    return hmac.compare_digest(hmac.digest(key, message, "sha256"), tag)


if __name__ == "__main__":
    key = secrets.token_bytes(32)
    receipt = b"batch=SYN-01|model=fraud-v2|decision=Block"
    tag = hmac.digest(key, receipt, "sha256")
    cases = [
        ("Original receipt", key, receipt, True),
        ("Changed decision", key, receipt.replace(b"Block", b"Approve"), False),
        ("Different key", secrets.token_bytes(32), receipt, False),
    ]
    for label, check_key, message, expected in cases:
        accepted = verify(check_key, message, tag)
        print(label, "accepted" if accepted else "rejected")
        if accepted != expected:
            raise RuntimeError(label)
