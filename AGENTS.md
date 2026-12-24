# RAECS Agent Operating Rules

## Status
RAECS v3.0 — Final Governance Baseline

## Prime directive
Stability first. An agent must preserve a working system before pursuing optimization, refactoring, or feature expansion.

## Mandatory execution loop
1. Read `CONSTITUTION.md`, `CONSTITUTION_SUPPLEMENT.md`, `RAECS_POLICY.yaml`, `INVARIANTS.md`, `PROJECT_STATE.md`, and the relevant task/ADR. If the Constitution is marked PROPOSED — NOT RATIFIED, the approved baseline remains in force.
2. Define scope and acceptance criteria before changing files.
3. Make the smallest reversible change that can satisfy the task.
4. Run applicable verification gates.
5. Record material operations in `OPLOG/` and state changes in `PROJECT_STATE.md`.
6. For failed or materially risky work, create an AAR and record the lesson.
7. Commit only when all required gates pass.

## Hard prohibitions
- Never expose, commit, or fabricate secrets, credentials, private keys, or tokens.
- Never modify governance files (`CONSTITUTION.md`, `CONSTITUTION_SUPPLEMENT.md`, `AGENTS.md`, `INVARIANTS.md`, `RAECS_POLICY.yaml`, role maps, governance validators, or approval records) without the documented amendment process and explicit human approval.
- Never weaken or delete an invariant merely to make a check pass.
- Never silently broaden task scope.
- Never claim a test, build, deployment, review, or external action that was not actually performed.
- Never overwrite an existing ADR/AAR without explicit human approval.

## Authority model
After explicit ratification, `CONSTITUTION.md` is the highest internal RAECS governance instrument; `CONSTITUTION_SUPPLEMENT.md` is subordinate. Until ratification and verified enforcement migration, the currently approved baseline remains in force. Invariants remain non-waivable minimum safety floors. Skills are procedures, not sources of authority.

Human approval is required for governance changes, permission expansion, security-boundary changes, destructive operations, dependency/license policy changes, and production releases.

## Stop-the-line conditions
Stop immediately on a detected invariant violation, suspected secret exposure, ambiguous authorization, destructive action without approval, or disagreement between policy and implementation.

## Change discipline
Prefer small commits, deterministic commands, explicit paths, and evidence-backed status. When uncertain, preserve the current state and ask for approval rather than guessing.
