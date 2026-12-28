# ADR-001: Establish a Constitutional Governance Layer
**Status:** PROPOSED — awaiting human review and approval  
**Date:** 2026-12-24  
**Decision owners:** Human repository owner  
**Related documents:** `CONSTITUTION.md`, `CONSTITUTION_SUPPLEMENT.md`

## Context
The current RAECS v3 baseline contains `AGENTS.md`, `INVARIANTS.md`, `RAECS_POLICY.yaml`, `RAECS_ROLES.yaml`, enforcement scripts, and a constitution-related skill. However, it does not contain a standalone ratified constitutional instrument. The current architecture and skill-routing text place policy, agent rules, and invariants at the top without an explicit constitutional precedence model.

This creates ambiguity around authority, conflict resolution, amendment rules, and the difference between a procedure (skill) and a permission (authority).

## Decision proposed
Create two root-level draft documents:
1. `CONSTITUTION.md` — the highest internal governance instrument after explicit human ratification.
2. `CONSTITUTION_SUPPLEMENT.md` — a subordinate operational interpretation and control specification.

The documents remain marked PROPOSED until separately ratified. The existing approved baseline remains in force during review.

## Authority model proposed
External law, platform requirements, and mandatory safety constraints remain binding. Within RAECS, the ratified Constitution is supreme. The Supplement is subordinate. Invariants remain non-waivable minimum system properties. Machine policy, agent rules, role maps, skills, scripts, CI, and task instructions must be consistent with the higher instruments. Compatible stricter safeguards remain valid; irreconcilable conflicts require stop-the-line and human review.

## Alternatives considered
- **Keep only the constitution skill:** rejected because a procedural skill is not a complete source of authority.
- **Place the constitution under SKILLS/:** rejected because skills are procedures and must not be confused with governance authority.
- **Make the policy file the supreme authority:** rejected because a machine-readable configuration cannot adequately define human authority, rights, interpretation, and constitutional amendment.
- **Immediately replace current governance files:** rejected because that would mix drafting, approval, and enforcement migration and create an unsafe unreviewed baseline change.

## Consequences
### Benefits
- Explicit authority hierarchy and conflict handling.
- Clear distinction between authority, constraints, operational policy, and procedures.
- Formal approval and amendment lifecycle.
- A defined path for mapping constitutional rules into automated enforcement.

### Costs and risks
- Additional governance documentation and maintenance.
- Existing documents and validators will need a carefully scoped consistency migration after ratification.
- Text alone cannot enforce controls; scripts, CI, branch protection, and negative tests must be implemented and verified.
- Incorrect hierarchy or ambiguous clauses could create false confidence; human review is required.

## Scope of this proposal
This draft adds only the two proposed documents and this ADR on an isolated branch. It does not change `main`, existing governance files, scripts, CI, roles, policy, or release behavior. It does not constitute ratification.

## Required follow-up before adoption
1. Human review of both draft documents and this ADR.
2. Resolve comments and approve exact text.
3. Prepare a separate enforcement-migration plan covering protected paths, policy schema, architecture diagram, routing guidance, validators, CI, roles, and tests.
4. Add positive and negative tests, including unauthorized governance mutation and conflicting lower-level instruction cases.
5. Obtain explicit ratification before marking the Constitution effective.
6. Merge only after approval and required gates pass.

## Approval
- Human decision: **PENDING**
- Approved version: **NONE**
- Effective date: **NOT EFFECTIVE**
