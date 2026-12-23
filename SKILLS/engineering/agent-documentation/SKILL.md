---
name: agent-documentation
description: Write and maintain concise, reliable instructions and skills consumed by AI agents.
source: Adapted from Matt Pocock's writing-for-agents guidance, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Agent documentation — RAECS adaptation

## Design principles
- Write observable actions and decision rules, not aspirations.
- Separate ordered steps from reference material.
- Use context pointers that state both what a target contains and when to read it.
- Keep always-loaded instructions short; move conditional detail behind precise pointers.
- Give each branch a clear trigger; remove redundant synonyms and duplicate rules.
- Define entry conditions, inputs, outputs, stop conditions, and evidence.
- Prefer deterministic checks for mechanical rules; reserve prose for judgement that cannot be automated.
- Use examples only when they clarify a real ambiguity.

## Review checklist
1. Is every instruction actionable and testable?
2. Does it conflict with AGENTS.md, policy, or invariants?
3. Is any rule duplicated or placed at the wrong information level?
4. Are references valid and maintained?
5. Does the document assume unavailable tools, agents, trackers, or runtime features?
6. Does it state what to do when required information or a tool is unavailable?

## Guardrails
Do not change root governance instructions or policies without the required ADR and explicit human approval. Do not claim that a skill is automatically invoked unless the runtime supports that invocation mechanism.
