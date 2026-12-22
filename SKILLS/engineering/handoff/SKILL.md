---
name: handoff
description: Produce a compact, verifiable handoff so another agent or session can continue safely.
source: Adapted from Matt Pocock's handoff workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Engineering handoff — RAECS adaptation

## Procedure
1. State the handoff timestamp and warn that repository state may have changed.
2. Verify current branch, commit, working-tree state, open PRs, and task status when tools are available.
3. Summarise the goal, confirmed decisions, scope, constraints, and unresolved questions.
4. Point to authoritative artifacts (specs, ADRs, diffs, logs, test reports) rather than duplicating them.
5. List exact next actions and their prerequisites.
6. Name relevant RAECS skills for the next session.
7. Redact credentials, tokens, private user data, and sensitive log content.

## Guardrails
Do not claim a branch, PR, test, or deployment is current without checking it. Do not write to a project or temporary directory unless the user requested a saved handoff; otherwise return the handoff in the conversation.
