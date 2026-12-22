---
name: requirements-discovery
description: Clarify user intent, constraints, success criteria, and forbidden actions before planning a material change.
source: Adapted from Matt Pocock's grill-with-docs and grilling workflows, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Requirements discovery — RAECS adaptation

## Procedure
1. Inspect known project context first; do not ask the user to repeat facts already available.
2. Restate the requested outcome in plain language.
3. Identify ambiguity in actors, workflows, inputs, outputs, edge cases, constraints, and acceptance criteria.
4. Ask one focused question at a time when an answer materially changes the design.
5. Distinguish confirmed requirements, assumptions, and out-of-scope items.
6. Capture purpose, allowed paths, forbidden actions, approval boundaries, rollback expectations, and verification needs.
7. Present a concise requirement baseline for human confirmation before implementation.

## Guardrails
- Do not turn this process into an endless interview; stop when requirements are sufficiently testable.
- Do not broaden scope or infer permission from silence.
- Governance changes, destructive actions, permission changes, and release decisions remain subject to RAECS human approval.
