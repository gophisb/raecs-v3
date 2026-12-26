# Task Ledger

RAECS uses explicit task IDs to keep agent work bounded and auditable.

| Task ID | Description | Status | Owner | Evidence |
|---|---|---|---|---|
| RAECS-300 | Establish v3.0 governance baseline | DONE | human/agent | repository baseline |
| RAECS-301 | Harden verification scripts | DONE | agent | `scripts/` |
| RAECS-302 | Run release verification | DONE | release operator | `EVALS/RELEASE-VERIFICATION.md` (2026-12-24) |
| RAECS-303 | Add governed frontend-design skill and routing | IN_PROGRESS | agent | `SKILLS/engineering/frontend-design/SKILL.md`; ADR-20261223-001 |
| RAECS-310 | Stage 1-2: MIT license, 58-test gate suite, `scripts/init.sh` adoption | DONE | agent/human | commits `0298923`, `2ffd0a1`; `scripts/tests/` |
| RAECS-311 | Stage 3: restore evidence-chain and consensus gates, populate real evidence | DONE | agent/human | commit `7913415`; `EVALS/RELEASE-VERIFICATION.md`; `OPLOG/2026-12.log` |
| RAECS-312 | Stage 4: CI evidence artifacts, branch-protection guide, end-to-end break tests | DONE | agent/human | commit `bb4c6e5`; `.github/workflows/raecs.yml`; `RUNBOOK.md` |
| RAECS-313 | Stage 5: Makefile, v3.1.0 version alignment, release tag | DONE | agent/human | ADR-20261224-001; tag `v3.1.0` |
| RAECS-314 | Review stage 4: fail-closed evidence chain, protected gate machinery, required LICENSE presence | DONE | agent/human | adversarial-review remediation; `scripts/evidence-chain.sh`, `scripts/git-integrity.sh`, `scripts/scope_check.py`; full suite and release gate evidence in review-stage reports |
| RAECS-315 | Review stage 8: signed governance approval replacing self-asserted status/env approval | DONE | agent/human | `scripts/git-integrity.sh`; `EVALS/GOVERNANCE-APPROVAL.md.sig`; `EVALS/governance-allowed-signers`; reviewer re-key required before production reliance; stage-9 re-attack pending |

## Rules
- Every material task gets a unique ID.
- Do not silently change task scope.
- A failed task is not marked DONE; use an AAR where appropriate.
- Closed tasks must point to evidence.
