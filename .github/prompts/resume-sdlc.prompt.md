Resume the Agentic SDLC workflow for story [STORY_ID].

Read `state/[STORY_ID].json`, all artifacts under `artifacts/[STORY_ID]/`, and the current repository state. Verify the last completed and approved phase. Continue from the next phase only; do not repeat approved phases unless the artifacts are missing or invalid. Enforce human approval after each phase and do not create a remote PR without explicit approval.
