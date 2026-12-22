---
name: retrospective
description: Review a completed engineering session and propose measurable improvements to the agent environment and project guardrails.
source: Adapted from Matt Pocock's retro workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Engineering retrospective — RAECS adaptation

## Evidence sources
Use the current session or the exact session the human names. Inspect available diffs, logs, test output, CI workflow, and project instructions. Do not infer events from memory alone.

## Review categories
1. Navigation: missing pointers, unclear ownership, repeated discovery.
2. Automated checks: existing but unwired checks, missing deterministic guardrails, flaky checks.
3. Standards: distinguish mechanical rules (automate them) from judgement calls (document them).
4. Agent instructions: stale, duplicated, contradictory, or ineffective instructions.
5. Tool economy: repeated or unnecessarily expensive operations.
6. Information access: missing read-only logs, docs, or safe observability.
7. No-ops: instructions that do not measurably change behaviour.

## Output
For each finding provide evidence, impact, proposed correction, cost, and a way to verify improvement. Rank by expected value and risk.

## Guardrails
Do not rewrite instructions or add checks during the retrospective unless the human separately authorizes implementation. Read existing project checks before proposing replacements. Never recommend storing secrets in logs or agent context.
