# Manual test cases — Sample Task API

| ID | Scenario | Steps | Expected result |
|---|---|---|---|
| TC-001 | Create task | POST `/tasks` with a valid title | 201; task is returned with generated ID and `completed=false` |
| TC-002 | Reject empty title | POST `/tasks` with empty title | 422 validation response |
| TC-003 | List tasks | GET `/tasks` after creating tasks | 200; created tasks are returned |
| TC-004 | Complete task | PATCH `/tasks/{id}` with `completed=true` | 200; returned task is completed |
| TC-005 | Update missing task | PATCH unknown ID | 404 Task not found |
| TC-006 | Delete task | DELETE existing ID | 204; task no longer appears in list |
| TC-007 | Delete missing task | DELETE unknown ID | 404 Task not found |
| TC-008 | Health check | GET `/health` | 200; status is `ok` |
