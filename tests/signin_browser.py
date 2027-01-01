"""Run Chrome against isolated HTTPS accounts without changing machine trust."""
import argparse
import hashlib
import secrets
import os
import runpy
import subprocess
import tempfile
import threading
from pathlib import Path

from cryptography.fernet import Fernet
from werkzeug.serving import make_server, make_ssl_devcert


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manual", action="store_true", help="Open an isolated Chrome window for manual review")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        cert, key = make_ssl_devcert(str(Path(tmp) / "test"), host="localhost")
        invite = secrets.token_urlsafe(24)
        os.environ.update(MERROWGATE_INVITE_HASH=hashlib.sha256(invite.encode()).hexdigest(),
                          MERROWGATE_AUTH="1", MERROWGATE_ACCOUNTS=str(Path(tmp) / "accounts.db"),
                          MERROWGATE_SESSION_KEY=Fernet.generate_key().decode(),
                          MERROWGATE_SEED_KEY=Fernet.generate_key().decode())
        app = runpy.run_path("app.py")["app"]
        with make_server("127.0.0.1", 8000 if args.manual else 0, app, ssl_context=(cert, key)) as server:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                env = {k: v for k, v in os.environ.items() if not k.startswith("MERROWGATE_")}
                env.update(TEST_INVITE=invite, NODE_EXTRA_CA_CERTS=cert, TEST_ORIGIN=f"https://localhost:{server.server_port}")
                command = ["node", "tests/signin.cjs"]
                if args.manual:
                    command.append("--manual")
                subprocess.run(command, env=env, check=True)
            finally:
                server.shutdown()


if __name__ == "__main__":
    main()
