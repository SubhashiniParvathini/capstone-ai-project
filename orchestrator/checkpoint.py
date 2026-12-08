"""Small checkpoint helper; no database required for workflow state."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "state"
TEMPLATE = ROOT / "orchestrator" / "checkpoint.template.json"


def create_checkpoint(story_id: str) -> Path:
    safe_id = "".join(c for c in story_id if c.isalnum() or c in "-_ ").strip().replace(" ", "-")
    if not safe_id:
        raise ValueError("story_id must contain letters or numbers")
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    target = STATE_DIR / f"{safe_id}.json"
    if target.exists():
        raise FileExistsError(target)
    data = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    data["story_id"] = safe_id
    data["status"] = "in_progress"
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    target.write_text(json.dumps(data, indent=2), encoding="utf-8")
    (ROOT / "artifacts" / safe_id).mkdir(parents=True, exist_ok=True)
    return target


def update_checkpoint(story_id: str, phase: int, status: str, artifact: str | None = None) -> dict[str, Any]:
    path = STATE_DIR / f"{story_id}.json"
    if not path.exists():
        raise FileNotFoundError(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if phase < 1 or phase > 8:
        raise ValueError("phase must be between 1 and 8")
    if status not in {"in_progress", "awaiting_approval", "approved", "rejected", "completed"}:
        raise ValueError("unsupported phase status")
    data["current_phase"] = phase
    data["status"] = status
    if status == "approved":
        if phase not in data["approved_phases"]:
            data["approved_phases"].append(phase)
        data["last_completed_phase"] = max(data["last_completed_phase"], phase)
    elif status == "rejected" and phase not in data["rejected_phases"]:
        data["rejected_phases"].append(phase)
    if artifact and artifact not in data["artifacts"]:
        data["artifacts"].append(artifact)
    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Create or update an SDLC workflow checkpoint")
    parser.add_argument("story_id")
    parser.add_argument("--phase", type=int)
    parser.add_argument("--status", choices=["in_progress", "awaiting_approval", "approved", "rejected", "completed"])
    parser.add_argument("--artifact")
    args = parser.parse_args()
    if args.phase is None:
        print(create_checkpoint(args.story_id))
    else:
        print(json.dumps(update_checkpoint(args.story_id, args.phase, args.status or "awaiting_approval", args.artifact), indent=2))
