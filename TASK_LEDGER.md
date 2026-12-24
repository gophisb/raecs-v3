# Task Ledger

RAECS uses explicit task IDs to keep agent work bounded and auditable.

| Task ID | Description | Status | Owner | Evidence |
|---|---|---|---|---|
| RAECS-300 | Establish v3.0 governance baseline | DONE | human/agent | repository baseline |
| RAECS-301 | Harden verification scripts | DONE | agent | `scripts/` |
| RAECS-302 | Run release verification | PENDING | release operator | `EVALS/` |
| RAECS-303 | Add governed frontend-design skill and routing | IN_PROGRESS | agent | `SKILLS/engineering/frontend-design/SKILL.md`; ADR-20261223-001 |
| RAECS-304 | Enforce immutable per-task path scope in addition to project intent scope | IN_PROGRESS | agent | `EVALS/TASK_SCOPES/RAECS-304.yaml`; proposed `scripts/scope_check.py` integration |

## Rules
- Every material task gets a unique ID.
- Do not silently change task scope.
- A failed task is not marked DONE; use an AAR where appropriate.
- Closed tasks must point to evidence.
