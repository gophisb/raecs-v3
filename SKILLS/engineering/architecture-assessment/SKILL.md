---
name: architecture-assessment
description: Identify high-value, evidence-backed opportunities to improve architecture without starting an unapproved refactor.
source: Adapted from Matt Pocock's improve-codebase-architecture workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Architecture assessment — RAECS adaptation

## Purpose
Find architectural friction and propose small, high-leverage improvements. This is an assessment skill, not permission to refactor.

## Procedure
1. Read architecture, invariants, relevant ADRs, domain terminology, and current project state.
2. Ask for a target area when the user names one; otherwise inspect recent change history and identify hotspots.
3. Trace real callers, data flow, failure paths, and tests. Record concrete navigation or coupling friction.
4. Evaluate module cohesion, interface complexity, locality, test seams, duplication, and compatibility.
5. For material design concerns, use the [SOLID design principles](../solid-design/SKILL.md) as a diagnostic lens: assess responsibility boundaries, real extension points, behavioral substitutability, capability-focused interfaces, and dependency direction. Mark irrelevant principles not applicable; do not prescribe abstractions without evidence.
6. Apply the deletion test: would removing a shallow layer concentrate complexity in a clearer owner, or merely move it?
7. Rank opportunities by user value, evidence, risk, reversibility, and likely maintenance cost.
8. Present findings with paths and evidence, options, and a recommended smallest next step. Keep assessment separate from implementation approval.

## Guardrails
- Do not spawn subagents unless the environment explicitly supports them and the user has authorized their use.
- Do not generate an HTML report or modify files unless explicitly requested.
- Do not turn an assessment into a broad refactor.
- Any material architectural decision follows RAECS ADR and human-approval rules.
