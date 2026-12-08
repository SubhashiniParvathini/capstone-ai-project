# Repository instructions

You are working in the Capstone AI Project. Follow the eight-phase workflow defined in `README.md` and `orchestrator/workflow.json`.

- Use specialist agents for phase work; the orchestrator coordinates and hands off.
- Human approval is mandatory after every phase. Never self-approve.
- Read the existing repository before proposing or changing architecture. This is a brownfield-aware workflow; do not replace working code unnecessarily.
- Prefer small, testable changes. Preserve existing conventions and dependencies.
- Generate and maintain Markdown artifacts under `artifacts/<story-id>/`.
- Save checkpoint state under `state/<story-id>.json` after each phase.
- Never invent Jira/GitHub/Confluence credentials, project identifiers, URLs, or successful integration results.
- Use environment variables and adapter interfaces for integrations. Never print or commit secrets.
- Do not execute destructive commands, push branches, merge, or create a remote PR without explicit human approval for that action.
- Limit phase retries to 3 unless the human changes the limit.
- If requirements are ambiguous, ask focused clarification questions and mark unresolved items as `OPEN`; do not guess.
- If the user requests a new model, framework, or database, explain the trade-off and get approval before introducing it.
