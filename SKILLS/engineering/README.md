# RAECS Engineering Skills

This directory contains RAECS-adapted engineering procedures. The root constitution, policy, invariants, and enforcement gates always take precedence. Skills do not grant permissions.

## Skill count
26 engineering skills are included in this integration, plus the original RAECS constitution skill under `SKILLS/constitution/` (27 skill files total).

## Index
- [Skill routing](skill-routing/SKILL.md) — choose the smallest relevant skill sequence.
- [Requirements discovery](requirements-discovery/SKILL.md) — clarify intent, scope, constraints, and acceptance.
- [Domain modeling](domain-modeling/SKILL.md) — precise terminology and domain decisions.
- [Specification](specification/SKILL.md) — turn confirmed needs into testable specs.
- [Task decomposition](task-decomposition/SKILL.md) — vertical slices and dependency graph.
- [Implementation](implementation/SKILL.md) — bounded, reversible execution.
- [TDD](tdd/SKILL.md) — behaviour-first testing through agreed seams.
- [Bug diagnosis](diagnosing-bugs/SKILL.md) — reproducible, falsifiable debugging.
- [Code review](code-review/SKILL.md) — requirements, standards, security, and regression review.
- [Codebase design](codebase-design/SKILL.md) — cohesive modules and testable interfaces.
- [SOLID design principles](solid-design/SKILL.md) — apply SRP, OCP, LSP, ISP, and DIP proportionately, with agent capability and security boundaries.
- [Architecture assessment](architecture-assessment/SKILL.md) — evidence-backed improvement opportunities.
- [Prototyping](prototyping/SKILL.md) — isolated experiments that answer one question.
- [Research](research/SKILL.md) — primary-source, evidence-backed technical research.
- [Issue triage](issue-triage/SKILL.md) — classify and clarify incoming work.
- [Pull request preparation](pull-request-preparation/SKILL.md) — concise PR body and merge-risk evidence.
- [Retrospective](retrospective/SKILL.md) — improve guardrails from session evidence.
- [Agent documentation](agent-documentation/SKILL.md) — maintain precise instructions and skills.
- [Handoff](handoff/SKILL.md) — verified context transfer between sessions.
- [Wayfinding](wayfinding/SKILL.md) — map large initiatives into decisions before implementation.
- [Guided setup](guided-setup/SKILL.md) — safely guide human-only setup and provisioning steps.
- [Engineering teaching](engineering-teaching/SKILL.md) — short, goal-linked lessons with retrieval practice.
- [Stakeholder questionnaire](stakeholder-questionnaire/SKILL.md) — capture asynchronous stakeholder knowledge.
- [Frontend design](frontend-design/SKILL.md) — create distinctive, subject-grounded, accessible interfaces under explicit approval and verification controls.
- [Browser UI E2E testing](browser-ui-e2e-testing/SKILL.md) — prove browser behavior, visual states, recordings, interaction performance, and execution evidence.
- [Governed quality loops](governed-quality-loops/SKILL.md) — evaluate Pyqual-like quality orchestrators under read-only, sandboxed, task-bounded controls; no default auto-fix authority.

## Governance and enforcement
- [Original constitution skill](../constitution/SKILL.md)
- [Upstream source audit](../SOURCE-AUDIT.md)
- [Third-party notices](../THIRD-PARTY-NOTICES.md)

RAECS scripts and CI are the enforcement layer. Missing, unavailable, or unrun checks must never be represented as passed. Automatic skill discovery depends on the agent runtime; this Markdown library alone does not guarantee invocation.

## Upstream
Curated adaptations from Matt Pocock's `mattpocock/skills`, pinned to `6634aff3416b6cd9cc6ac825ab68349096ff35eb`. See the source audit for the upstream skill decisions. The browser UI E2E procedure is separately adapted from OpenClaw at a pinned commit; see the source audit and third-party notices.
