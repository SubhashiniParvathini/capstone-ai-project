# Capstone AI Project (GitHub Copilot)

A starter repository for an orchestrator-led, human-approved SDLC workflow. It is aligned to the eight phases described in the capstone meeting: Requirements, Architecture, Design Review, Implementation Planning, Implementation, Code Review, Verification, and PR Creation.

> This is a working scaffold, not a claim that Jira/GitHub/Confluence are already connected. Integration adapters intentionally contain placeholders. Run the workflow with GitHub Copilot Chat/Agent Mode in this repository.

## What is included

- `.github/agents/`: one orchestrator and specialist agents for the eight phases.
- `.github/instructions/`: repository-wide rules and phase-specific instructions.
- `.github/prompts/`: reusable prompts to start/resume the workflow.
- `.github/skills/`: reusable requirements and test-design guidance.
- `integrations/`: Jira, GitHub and Confluence adapter placeholders.
- `orchestrator/`: checkpoint format and workflow rules.
- `artifacts/`: per-story generated documents, one file per phase.
- `sample-app/`: a tiny FastAPI + SQLite task API used only as a demo target.

## Prerequisites

- VS Code with GitHub Copilot Chat/Agent Mode, or GitHub Copilot CLI.
- Python 3.11+ for the sample application and its tests.
- Git. GitHub CLI (`gh`) is optional and is needed only if you want to create a real PR from the terminal.

## Quick start

1. Open this repository in VS Code.
2. Copy `.env.example` to `.env` and fill only the integrations you actually have. Never commit `.env`.
3. Open Copilot Agent Mode and select **SDLC Orchestrator**.
4. Start with `.github/prompts/start-sdlc.prompt.md` and provide a Jira key or a local requirement file.
5. The orchestrator runs phases 1–4, saves artifacts, and asks for human approval. It then asks whether to continue in the same context or resume in a fresh context from saved artifacts.
6. After approval, it runs phases 5–8. It must not push or create a remote PR until you explicitly approve the final PR action.

For a local-only demo, use `artifacts/sample-story/requirement-input.md` instead of Jira.

## Eight-phase workflow

| Phase | Agent | Main output |
|---|---|---|
| 1. Requirements | Requirements Agent | `requirements.md`, clarification log |
| 2. Architecture | Architecture Agent | `architecture.md` |
| 3. Design review | Design Review Agent | `design-review.md`, updated architecture if needed |
| 4. Implementation planning | Planning Agent | `impl-plan.md` |
| 5. Implementation | Implementation Agent | application code + unit tests |
| 6. Code review | Code Review Agent | `code-review.md`, findings |
| 7. Verification | Verification Agent | manual test cases + automation code + verification report |
| 8. PR creation | PR Agent | PR description, changelog, reviewer checklist; create PR only after approval |

## Human-in-the-loop rules

- Stop after every phase and present its outputs, assumptions, open questions and risks.
- Do not proceed until the human approves, rejects, or asks for changes.
- Never invent acceptance criteria, credentials, repository URLs, Jira project keys, or integration results.
- Keep retries bounded (default maximum: 3 per phase).
- Save a checkpoint after each phase. Resume from the last approved phase; do not silently restart.
- Keep the first four phases separate from implementation/review/verification/PR to control context size.

## Database: what is actually needed?

The **agent toolkit does not require a database**. Workflow checkpoints and generated documents are stored as JSON/Markdown under `state/` and `artifacts/` and can be committed with the project.

The optional demo application uses **SQLite**, a lightweight local database, to persist task records. It creates `sample-app/tasks.db` automatically when the app starts. No database server, cloud account, or manual schema setup is required. For a real target application, use its existing database; add database scripts only if the enhancement requires schema/data changes.

## Run the demo application

```bash
cd sample-app
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API. The SQLite file is created on first start.

Run unit/API tests:

```bash
cd sample-app
pip install -r requirements-dev.txt
pytest -q
```

The `automation/` folder contains a Playwright starter. The capstone meeting described automation **code generation** as the endpoint; it did not require execution. If your assigned capstone rubric requires execution, install Playwright and run the generated tests too.

## Integration setup (placeholders)

- Jira: set `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_PROJECT_KEY`.
- GitHub: use `gh auth login` or set `GITHUB_TOKEN` and `GITHUB_REPOSITORY`.
- Confluence: set `CONFLUENCE_BASE_URL`, `CONFLUENCE_EMAIL`, `CONFLUENCE_API_TOKEN`, `CONFLUENCE_SPACE_KEY`.
- Model: use the GitHub Copilot entitlement available in your environment. No model name, model version, or token quota was specified in the source requirements; do not hard-code one here.

The adapters currently fail safely with a clear `NotImplementedError` until configured. They do not make fake API calls.

## Suggested Git workflow

```bash
git init
git add .
git commit -m "chore: scaffold agentic SDLC toolkit"
```

Create a feature branch for each user story. The PR agent prepares the PR content; a human must approve any push/PR creation.
