# RAECS Project State

status: INTEGRATION_READY_FOR_VALIDATION
version: 3.0.0
baseline: engineering-governance
integration_branch: feature/browser-ui-e2e-testing-2026-12-24
last_verified: pending

## Current objective
Preserve the RAECS v3 governance baseline while integrating approved, curated engineering and design skills.

## System posture
- 24 RAECS-adapted engineering skills are present under SKILLS/engineering/ (25 skill files total including the original constitution skill).
- The original constitution skill remains under SKILLS/constitution/.
- All 39 Matt Pocock upstream SKILL.md files at the pinned commit were inventoried and classified in SKILLS/SOURCE-AUDIT.md.
- 24 upstream Matt Pocock skill files are represented by adaptations; 15 remain deferred or excluded with reasons.
- The human-supplied frontend-design guidance is separately adapted as an engineering skill; it is not counted as an upstream Matt Pocock skill.
- The OpenClaw control-ui-e2e workflow is separately adapted as browser-ui-e2e-testing from pinned commit 4df5c6a9d045d3263520ddfdd577ef6510407f66. Its portable visual-proof, interaction-profiling, and run-inspector references are included; project-specific OpenClaw APIs and commands are excluded.
- MIT attribution and full notices for both third-party sources are recorded in SKILLS/THIRD-PARTY-NOTICES.md.
- Root governance policy, invariants, and agent rules remain unchanged.
- Skill routing now selects browser-ui-e2e-testing for browser behavior, visual regression, recordings, and interaction profiling.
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
