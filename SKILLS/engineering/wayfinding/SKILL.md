---
name: wayfinding
description: Map a large, uncertain initiative into decision questions and a dependency-aware route before implementation.
source: Adapted from Matt Pocock's wayfinder workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Wayfinding — RAECS adaptation

Use when the destination is known but the route is not, and the work is too large or uncertain for one implementation session.

## Procedure

1. **Name the destination.** Define the observable end state: an approved specification, a resolved architecture decision, a migration plan, or another explicit outcome.
2. **Separate decisions from delivery.** List unanswered questions whose answers change the route. Do not disguise implementation tasks as decision questions.
3. **Map dependencies.** Record which decisions block others. Identify the currently answerable frontier.
4. **Classify each question.** Use research for facts, prototype for behaviour or usability uncertainty, requirements discovery for stakeholder intent, and architecture assessment for structural choices.
5. **Resolve one decision at a time.** Capture evidence, alternatives, the decision, its rationale, and consequences. Keep unresolved questions visible.
6. **Update the map.** Add newly discovered questions only when evidence reveals them. Mark out-of-scope matters explicitly.
7. **Stop at the handoff boundary.** When the route is clear, produce or update the specification and task graph; implementation follows the normal RAECS sequence.

## Required decision record

For each resolved question, record:
- Question and why it matters.
- Evidence and sources.
- Options considered.
- Decision and rationale.
- Consequences, risks, and follow-up questions.
- Human approver when the decision crosses an approval boundary.

## Guardrails

- Planning is the default; do not begin implementation merely because a decision map exists.
- Do not create, assign, close, or modify external tracker issues unless the user authorized that action.
- If no tracker is configured, use the existing TASK_LEDGER.md or a proposed local map; do not invent tracker conventions.
- Never claim that a decision is approved when it is only proposed.
- Preserve RAECS scope, approval, and evidence requirements.
