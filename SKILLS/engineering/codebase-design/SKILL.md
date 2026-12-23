---
name: codebase-design
description: Design cohesive modules with small, clear interfaces, explicit seams, and localised change.
source: Adapted from Matt Pocock, mattpocock/skills at 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Codebase design — RAECS adaptation

## Shared vocabulary
- **Module:** unit of behaviour with an interface and implementation.
- **Interface:** everything a caller must know, including inputs, outputs, invariants, errors, ordering, and configuration.
- **Seam:** place where behaviour can be changed or tested without editing the caller.
- **Adapter:** implementation that fulfils an interface at a seam.
- **Depth:** useful behaviour exposed through a simple interface.
- **Locality:** how well related changes and knowledge stay in one place.

## Design rules
1. Inspect current architecture and callers before proposing a new module or seam.
2. Prefer a small interface that hides cohesive complexity.
3. Introduce an abstraction only when a real variation or test need exists.
4. Prefer existing seams over adding new ones; agree new public test seams before implementation.
5. Avoid pass-through layers, speculative generality, duplicated policy, and broad refactors without a task need.
6. Preserve compatibility and make changes reversible where practical.

## Required design note
For material changes, record the problem, options considered, chosen interface, affected modules, migration/rollback plan, and verification strategy. Hard-to-reverse decisions require an ADR and human approval under RAECS.
