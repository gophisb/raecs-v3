---
name: task-decomposition
description: Break an approved specification into small, verifiable vertical-slice tasks with explicit dependencies.
source: Adapted from Matt Pocock's to-tickets workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Task decomposition — RAECS adaptation

1. Work from an approved spec or confirmed scope.
2. Split work into narrow, end-to-end vertical slices; each task must deliver a demonstrable behaviour or independently verifiable foundation.
3. Record each task's outcome, acceptance criteria, affected area, verification, and rollback considerations.
4. Declare only genuine blocking dependencies; identify tasks that can proceed independently.
5. Sequence foundational work before dependent work.
6. Flag wide refactors and use an expand–migrate–contract sequence rather than one risky all-at-once change.
7. Present the task graph for human review before execution.

Do not create or modify tracker issues unless the user explicitly authorizes publication. Never close parent issues or infer completion from code presence alone.
