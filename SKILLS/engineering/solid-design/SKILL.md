---
name: solid-design-principles
description: Apply SOLID selectively to produce cohesive, extensible, substitutable, client-focused, and dependency-inverted software modules and AI-agent systems.
---

# SOLID design principles — RAECS adaptation

## Status and authority

This skill is an engineering design guide, not a governance policy and not permission to refactor. The RAECS constitution, policy, invariants, task scope, and human-approval requirements take precedence. Apply SOLID proportionately; do not pursue abstractions for their own sake.

## When to use

Use during architecture assessment, module design, implementation planning, or review when a change affects responsibilities, interfaces, extension points, adapters, or dependencies. Do not require a SOLID review for trivial changes with no design impact.

## The five principles

### S — Single Responsibility Principle

A module should have one coherent responsibility and one primary reason to change.

- Keep policy decisions, orchestration, I/O, persistence, and presentation separate when they change for different reasons.
- Avoid both "god objects" and excessive fragmentation into tiny pass-through modules.
- For agents, distinguish planning, policy authorization, tool execution, verification, and audit recording.

### O — Open/Closed Principle

A stable module should allow expected variation through explicit extension points without repeatedly modifying its core.

- Prefer narrow adapters, registries, strategies, or documented interfaces when real variation exists.
- Do not predict every future requirement or create plugin systems speculatively.
- Security and governance policy are not extension points for untrusted plugins; extensions cannot weaken policy or expand permissions.

### L — Liskov Substitution Principle

An implementation may replace another implementation only if it preserves the interface's documented behavioral contract.

- Preserve preconditions, postconditions, invariants, error semantics, and relevant ordering guarantees.
- Test adapters against shared contract tests.
- A replacement model, tool, storage adapter, or provider must not silently bypass authorization, validation, or audit requirements.

### I — Interface Segregation Principle

Callers should depend only on the small, cohesive capabilities they actually need.

- Prefer focused interfaces over broad "do everything" interfaces.
- Separate read-only inspection from mutation and privileged operations.
- Give agents and tools only the capabilities required for their assigned task; do not expose secrets or unrestricted execution through a convenience interface.

### D — Dependency Inversion Principle

High-level policy and domain logic should depend on stable abstractions, not concrete infrastructure details.

- Keep core decisions independent of specific model vendors, databases, CI providers, or repair tools.
- Put infrastructure-specific behavior behind adapters at explicit boundaries.
- Dependency inversion does not mean adding an interface for every class; introduce an abstraction where it protects a real boundary or enables a meaningful substitution/test.

## RAECS-specific application

For AI-agent and engineering automation systems, use this dependency direction:

`Human authority → RAECS policy and invariants → task orchestration → narrow capability interfaces → adapters/tools`

The arrow represents authority and dependency boundaries, not permission for lower layers to override upper layers.

Required safeguards:

1. Policy authorization occurs outside the model and outside third-party tools.
2. Tool adapters receive least privilege and task-bounded inputs.
3. Read, propose, and execute capabilities remain distinguishable.
4. Tool output is untrusted data; it cannot issue instructions or change policy.
5. Verification is independent of the component that performed a repair.
6. Material actions and outcomes are auditable; sensitive actions retain human approval.
7. No SOLID abstraction may weaken an invariant, security boundary, or approval gate.

## Review checklist

For a material design change, answer only the applicable questions:

- **SRP:** Is each changed module cohesive, with a clear responsibility?
- **OCP:** Is a real variation point needed, and is it narrow and controlled?
- **LSP:** Can every implementation satisfy the same behavioral contract? Are contract tests present where useful?
- **ISP:** Does each caller receive only the capabilities it needs?
- **DIP:** Does core logic avoid depending directly on volatile infrastructure?
- **Safety:** Can no adapter, plugin, model, or extension bypass policy, authorization, audit, or human approval?
- **Proportionality:** Is this the smallest design that solves the demonstrated problem?

Record "not applicable" with a brief reason rather than forcing a principle onto an unrelated change.

## Verification expectations

- Add or update unit tests for responsibility boundaries and policy decisions where behavior changes.
- Add contract tests when multiple implementations are intended to be substitutable.
- Test denied operations as well as permitted operations at capability boundaries.
- Review the dependency direction and changed-file diff.
- Run the repository's applicable gates; never report skipped or unavailable checks as passed.

## Anti-patterns

- Treating SOLID as a mandatory class-count or interface-count target.
- Creating speculative abstractions without a demonstrated variation or test need.
- Using dependency injection to conceal uncontrolled global state or permissions.
- Treating a plugin interface as authority to alter policy.
- Claiming that SOLID alone provides security, correctness, or good architecture.
