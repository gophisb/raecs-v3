# Task Ledger

RAECS uses explicit task IDs to keep agent work bounded and auditable.

| Task ID | Description | Status | Owner | Evidence |
|---|---|---|---|---|
| RAECS-300 | Establish v3.0 governance baseline | DONE | human/agent | repository baseline |
| RAECS-301 | Harden verification scripts | DONE | agent | `scripts/` |
| RAECS-302 | Run release verification | PENDING | release operator | `EVALS/` |
| RAECS-303 | Approve and baseline governed continuous-improvement specification | DONE | human/agent | `DECISIONS/ADR-20261222-001-continuous-learning.md`; `EVALS/CONTINUOUS-IMPROVEMENT.md` |
| RAECS-304 | Define machine-readable learning candidate schema and dependency-free validator | PENDING | agent + human reviewer | schema, validator, positive/negative tests |
| RAECS-305 | Add privacy, redaction, provenance, and secret-exclusion tests | PENDING | agent + human reviewer | test fixtures and security-gate output |
| RAECS-306 | Evaluate semantic retrieval quality on approved non-sensitive fixtures | PENDING | evaluator | retrieval evaluation report |
| RAECS-307 | Design read-only evidence adapters and scheduled propose-only loops | BLOCKED | human + agent | requires RAECS-304–306 PASS and separate data-flow approval |

## Rules
- Every material task gets a unique ID.
- Do not silently change task scope.
- A failed task is not marked DONE; use an AAR where appropriate.
- Closed tasks must point to evidence.
- Runtime work must not be marked complete from documentation alone.
