# RAECS Project State

status: INTEGRATION_READY_FOR_VALIDATION
version: 3.0.0
baseline: engineering-governance
integration_branch: feature/frontend-design-skill-2026-12-23
last_verified: pending

## Current objective
Preserve the RAECS v3 governance baseline while integrating approved, curated engineering and design skills.

## System posture
- 23 RAECS-adapted engineering skills are present under SKILLS/engineering/ (24 skill files total including the original constitution skill).
- The original constitution skill remains under SKILLS/constitution/.
- All 39 upstream SKILL.md files at the pinned commit were inventoried and classified in SKILLS/SOURCE-AUDIT.md.
- 24 upstream skill files are represented by 22 adapted RAECS skills; 15 remain deferred or excluded with reasons.
- The human-supplied frontend-design guidance is separately adapted as the 23rd engineering skill; it is not counted as an upstream Matt Pocock skill.
- Upstream-specific tracker, subagent, worktree, Claude Code, and environment assumptions were excluded or adapted.
- Upstream source is pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb; MIT attribution and notice are recorded.
- Root governance policy, invariants, and agent rules remain unchanged.
- Frontend design routing requires current-state inspection, a two-pass plan and critique, explicit human approval before UI implementation, and evidence-based verification.
- Validation and CI results for this addition are pending; this branch is not approved for release.
- Human review is required before merge to main.

## Operational log
See OPLOG/2026-12.log for integration activity.

## SLO metrics
- mission_success_rate: not_measured
- regression_rate: not_measured
- scope_violations: not_measured
- invariant_violations: not_measured

## Release evidence
No release evidence has been generated for this integration branch.
