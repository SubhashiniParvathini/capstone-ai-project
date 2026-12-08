# Checkpoint state

The workflow does not need a database. Each story has one JSON checkpoint at `state/<story-id>.json`; generated phase outputs live in `artifacts/<story-id>/`.

Create a checkpoint:

```bash
python orchestrator/checkpoint.py DEMO-123
```

Mark phase 1 approved:

```bash
python orchestrator/checkpoint.py DEMO-123 --phase 1 --status approved --artifact requirements.md
```

The Copilot Orchestrator should update this file after each phase and read it when resuming in a new context.
