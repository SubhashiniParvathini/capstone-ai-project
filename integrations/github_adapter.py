"""GitHub integration placeholder. Prefer GitHub CLI or an approved API client."""
from __future__ import annotations
import os


def create_pull_request(title: str, body: str, head: str, base: str = "main") -> str:
    if not (os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")):
        raise RuntimeError("GitHub is not configured. Authenticate with `gh auth login` or set GITHUB_TOKEN.")
    raise NotImplementedError("Implement PR creation only after explicit human approval.")
