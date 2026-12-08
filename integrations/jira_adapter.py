"""Jira integration placeholder. Replace with REST or MCP-backed implementation."""
from __future__ import annotations
import os


def get_issue(issue_key: str) -> dict:
    required = ["JIRA_BASE_URL", "JIRA_EMAIL", "JIRA_API_TOKEN"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(f"Jira adapter is not configured. Missing: {', '.join(missing)}")
    raise NotImplementedError("Implement Jira REST/MCP retrieval here; do not log credentials.")


def add_comment(issue_key: str, comment: str) -> None:
    raise NotImplementedError("Implement Jira comment creation after approval.")
