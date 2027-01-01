"""Compatibility entry point for the invitation-only local desk."""
import os

os.environ["MERROWGATE_AUTH"] = "1"
from app import app

if not app.config["AUTHENTICATED"]:
    raise RuntimeError("Start the protected workspace in a separate process")
