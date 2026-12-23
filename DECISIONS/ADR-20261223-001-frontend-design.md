# ADR: Integrate governed frontend-design skill

- Status: ACCEPTED
- Date: 2026-12-23
- Decision ID: ADR-20261223-001
- Owner: project owner

## Context
RAECS needs a repeatable design procedure for creating and refining interfaces without falling into generic templates or allowing visual work to bypass engineering governance. The project owner supplied frontend-design guidance and explicitly approved its integration into RAECS 3.

## Constraints
- Scope: add one independent engineering skill and route relevant UI tasks to it.
- Security: skills grant no permissions; root policy, agent rules, and invariants remain authoritative.
- Compatibility: preserve existing skills and application behavior; do not add runtime dependencies.
- Reversibility: isolate the change on a dedicated branch and submit it for review before merge.

## Options considered
1. Keep the guidance only in chat, with no reusable repository procedure.
2. Add it as a standalone RAECS skill with routing, review, and evidence controls.
3. Modify the RAECS constitution or global policy to enforce visual design behavior.

## Decision
Choose option 2. Add `SKILLS/engineering/frontend-design/SKILL.md`, update the engineering skill index and routing, record the source and integration decision, and track validation. The skill requires current-state inspection, a two-pass design plan and distinctiveness critique, explicit human approval before modifying an existing UI, minimal implementation, accessibility, and evidence-based verification. Do not modify the constitution, invariants, or core policy.

## Consequences
### Positive
- UI design work gains a repeatable, subject-grounded process.
- Existing interface changes require inspection and an approved plan before implementation.
- Visual verification and unrun checks are reported honestly.

### Negative / risks
- Markdown skill presence does not guarantee automatic runtime invocation.
- Visual quality still requires actual rendering and human review.
- Routing and intent scope must remain synchronized with future skill changes.

## Verification
- Confirm skill metadata, index link, routing entry, source audit, task ledger, and project state.
- Run applicable RAECS policy, health, security, intent, invariant, and CI checks.
- Confirm root governance files and enforcement scripts are unchanged.
- Review the PR before merging.

## Approval
- Human approver: project owner (explicit approval in chat)
- Date: 2026-12-23
