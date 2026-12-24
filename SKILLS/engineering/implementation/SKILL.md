---
name: implementation
description: Execute an approved specification in small reversible slices under RAECS controls.
source: Adapted from Matt Pocock's implement and implement-spec workflows, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Implementation — RAECS adaptation

## Preconditions
- The task and acceptance criteria are approved.
- Relevant governance, invariants, architecture, and ADRs have been read.
- Scope, forbidden actions, and approval boundaries are explicit.
- Required test seams and rollback approach are understood.

## Execution
1. Inspect the working tree and current branch; never overwrite unrelated changes.
2. Work on a dedicated branch when the task warrants isolation.
3. Before changing responsibilities, interfaces, extension points, dependency direction, or agent/tool capability boundaries, consult the [SOLID design principles](../solid-design/SKILL.md). Apply only principles relevant to the demonstrated design problem; record non-applicable principles rather than forcing abstractions.
4. Implement one approved vertical slice at a time, using TDD where practical.
5. Keep changes minimal, reversible, and within approved paths.
6. Run focused checks frequently; run the full applicable gate set before checkpoint.
7. Record changed paths, commands, actual results, skipped checks, and remaining risks.
8. Request human review before protected governance changes, permission expansion, destructive operations, or release.

## Prohibitions
No unapproved dependencies, broad redesigns, hidden persistence, secret exposure, or claims of unrun tests. SOLID guidance does not expand the approved task scope or authorize refactoring. Do not assume subagents, worktrees, or issue-tracker integrations exist; use them only when the environment explicitly provides them.
