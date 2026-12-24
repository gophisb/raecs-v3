---
name: code-review
description: Review a bounded diff against repository standards, task requirements, security, and regression risk.
source: Adapted from Matt Pocock, mattpocock/skills at 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Code review — RAECS adaptation

## Inputs
Pin the base commit/branch and the task/spec. Confirm the diff is non-empty. Include tracked and untracked changes. If no spec exists, explicitly mark requirement review as unavailable.

## Review axes
1. **Requirements:** missing, partial, incorrect, or out-of-scope behaviour.
2. **Repository standards:** naming, structure, conventions, and documented design rules.
3. **Correctness:** edge cases, failure modes, data integrity, and compatibility.
4. **Security and permissions:** secrets, unsafe execution, trust boundaries, input validation, and privilege expansion.
5. **Tests and evidence:** meaningful coverage, reproducibility, and whether claimed checks actually ran.
6. **Maintainability:** duplication, unclear names, excessive coupling, shallow abstractions, and unnecessary complexity.
7. **SOLID (when the diff has material design impact):** consult the [SOLID design principles](../solid-design/SKILL.md) and assess only relevant responsibility boundaries, extension points, behavioral contracts, capability-focused interfaces, and dependency direction. Verify that no abstraction or adapter weakens authorization, least privilege, audit, or human approval. Mark irrelevant principles not applicable; do not demand refactoring unrelated to the task.

## Finding format
For each finding report severity, file/line, concrete evidence, impact, and a minimal corrective action. Separate confirmed defects from judgement calls. Do not manufacture findings to fill a quota.

## Rules
- Review the diff, not the author's intent.
- Do not silently edit the branch while reviewing.
- Do not approve a change that violates a mandatory invariant.
- Report unverified assumptions and unavailable checks.
- A human retains release and merge authority.
