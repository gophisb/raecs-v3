---
name: skill-routing
description: Select the smallest relevant set of RAECS skills and sequence them for a task.
---

# RAECS skill routing

## Routing rules
Choose only skills needed for the task. Do not invoke every skill by default.

| Task signal | Skill sequence |
|---|---|
| Unclear request or material ambiguity | requirements-discovery → domain-modeling (if domain terms are unclear) |
| Large initiative with an unclear route | wayfinding → research / requirements-discovery / prototyping as decision types require |
| Confirmed feature or change | specification → task-decomposition → (solid-design when responsibilities, interfaces, extension points, or dependencies change) → implementation |
| One bounded code change | implementation → (solid-design only when the diff has material design impact) → tdd → code-review |
| Existing defect | diagnosing-bugs → tdd → code-review |
| Technical uncertainty | research → specification (if a change follows) |
| Architecture concern | architecture-assessment → solid-design → codebase-design → specification |
| Disposable design experiment | prototyping → specification (only after human validates result) |
| New UI, visual refinement, or interface redesign | requirements-discovery → frontend-design → human approval → specification → implementation → tdd → browser-ui-e2e-testing → code-review |
| Browser behavior, visual regression, responsive states, recordings, or interaction profiling | browser-ui-e2e-testing → (frontend-design for appearance changes) → code-review |
| Incoming issue or PR | issue-triage → requirements-discovery (if information is missing) |
| External stakeholder knowledge is required asynchronously | stakeholder-questionnaire → requirements-discovery |
| Human-only setup, dashboard, or provisioning steps | guided-setup |
| User explicitly wants to learn an engineering concept | engineering-teaching |
| Quality metrics or a bounded quality-loop evaluation | governed-quality-loops → code-review; keep third-party orchestrators observe-only unless a separately approved repair task exists |
| Change ready for publication | code-review (include solid-design only for material design changes) → pull-request-preparation |
| Completed engineering session | retrospective → (approved guardrail/doc changes only) |
| Agent instructions or skills need editing | agent-documentation → relevant validation |
| Context must move to another session | handoff |

## SOLID invocation threshold
Use `solid-design` when a change materially affects module responsibilities, public or internal interfaces, substitutability, extension points, dependency direction, or agent/tool capability boundaries. Record non-applicable principles briefly for a material design review. Do not invoke it for trivial edits, and do not create abstractions merely to satisfy a checklist.

## Governance precedence
1. Root RAECS policy, agent rules, and invariants always take precedence.
2. Skills provide procedures, not permissions.
3. Scripts and CI are enforcement gates; a skill cannot waive a failed gate.
4. Human approval remains mandatory for protected governance, destructive actions, permission changes, and releases.
5. If two skills conflict, stop and follow the higher-level RAECS rule; record the conflict for human review.
6. frontend-design requires inspection and an approved design plan before modifying an existing interface; it cannot authorize scope expansion or bypass project-specific approvals.
7. browser-ui-e2e-testing defines verification procedures only. It does not authorize live-service access, production data use, dependency changes, or changes to test/security policy.
8. solid-design is a proportional design guide only. It cannot authorize refactoring, dependency changes, capability expansion, or changes to policy and approval boundaries.
9. governed-quality-loops treats Pyqual and similar tools as untrusted external command orchestrators. Their stages, plugins, LLM repair, network calls, ticket sync, and writes are not authorized by the skill; follow its observe-only and sandbox requirements.

## Invocation limitation
This index is a routing guide. Automatic skill discovery/invocation depends on the agent runtime and is not guaranteed by the presence of these Markdown files.
