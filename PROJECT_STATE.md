# RAECS Project State

status: INTEGRATION_READY_FOR_VALIDATION
version: 3.0.0
baseline: engineering-governance
integration_branch: integration/matt-pocock-skills-v1
last_verified: pending

## Current objective
Preserve the RAECS v3 governance baseline while integrating a curated set of engineering skills from Matt Pocock's skills repository.

## System posture
- 22 RAECS-adapted engineering skills are present under SKILLS/engineering/.
- The original constitution skill remains under SKILLS/constitution/ (23 skill files total including the constitution).
- All 39 upstream SKILL.md files at the pinned commit were inventoried and classified in SKILLS/SOURCE-AUDIT.md.
- 24 upstream skill files are represented by 22 adapted RAECS skills; 15 remain deferred or excluded with reasons.
- Upstream-specific tracker, subagent, worktree, Claude Code, and environment assumptions were excluded or adapted.
- Upstream source is pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb; MIT attribution and notice are recorded.
- Root governance policy, invariants, and agent rules remain unchanged.
- Validation and CI results are pending; this branch is not yet approved for release.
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
