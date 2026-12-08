---
applyTo: "**/*.py"
---
# Python rules
- Type annotate public functions.
- Use environment variables for secrets and external configuration.
- Keep adapters isolated from business logic.
- Add tests for happy paths and meaningful failure paths.
- Avoid adding a database dependency to the toolkit; SQLite is only for the optional sample application.
