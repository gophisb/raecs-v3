---
name: frontend-design
description: Plan, critique, and refine distinctive, accessible user interfaces grounded in the product's subject matter, under RAECS approval and change controls.
source: Adapted from frontend-design guidance supplied by the human project owner; RAECS-specific governance and implementation boundaries added.
---

# Frontend design — RAECS skill

## Purpose

Create interfaces with a deliberate visual identity and clear user experience. Design decisions must arise from the product's subject, audience, content, platform, and existing visual language—not from generic UI templates.

This skill is a design procedure. It grants no implementation, repository, deployment, data, or release permissions.

## Preconditions

- Read the relevant project state, design system, architecture, requirements, and applicable ADRs.
- Identify the product, its users, primary task, platform, and actual content.
- For an existing interface, inspect the current implementation and rendered experience before proposing changes.
- Record the current working state and protect unrelated changes.
- Confirm the requested scope. Do not infer permission for a broad redesign from a request to fix one visual defect.

If the subject, audience, or primary job is genuinely unclear, propose one concrete interpretation and ask the human to confirm it before design work proceeds.

## Two-pass design process

### Pass 1 — Design plan (before code)

Produce a compact, reviewable plan containing:

1. **Visual identity:** State the product-specific design idea and the one memorable visual feature. Avoid generic SaaS styling unless the brief justifies it.
2. **Color tokens:** Name 4–6 core colors with exact hex values and explain each role (surface, text, accent, state, imagery support). Check contrast.
3. **Typography:** Select one or two suitable type families, assign roles, and define a restrained scale, weights, line lengths, and line-height. Consider language, script, legibility, and available font delivery.
4. **Layout:** Describe hierarchy, responsive behavior, spacing, image treatment, and alignment. Include a small ASCII wireframe when it helps compare materially different compositions. State whether content is left-, right-, center-aligned, or justified and why.
5. **Interaction and copy:** Define navigation, action labels, loading/empty/error/success states, focus behavior, and any motion that communicates a user-triggered change.
6. **Constraints:** List untouched functionality, data, routes, assets, dependencies, supported devices, and other forbidden changes.

### Pass 2 — Distinctiveness review (before code)

Challenge the plan against the actual brief:

- Identify any choice that could be copied unchanged into an unrelated product.
- Check for template defaults: generic card grids, arbitrary gradients, decorative labels, indiscriminate rounded corners, meaningless numbering, excessive borders, or repeated entrance animations.
- Replace generic choices with subject-specific decisions and explain what changed and why.
- Spend visual emphasis in one memorable place; keep supporting elements restrained.
- Confirm the plan serves the user's task, content hierarchy, and existing product identity.
- Present the revised plan and obtain explicit human approval before changing an existing interface or writing implementation code.

Do not skip this review because a design reference or screenshot was supplied.

## Implementation rules

After approval:

1. Make the smallest change that achieves the agreed visual outcome.
2. Preserve existing behavior, routes, state, data, permissions, accessibility semantics, and integrations unless each change is explicitly approved.
3. Prefer existing project components, tokens, and dependencies. Do not add a dependency without approval.
4. Keep CSS selectors predictable. Check specificity and cascade interactions; avoid broad selectors that unexpectedly override component styles.
5. Use semantic structure, responsive layouts, visible keyboard focus, accessible names, adequate contrast, and reduced-motion preferences.
6. Use motion sparingly. Prefer motion that responds to a user action and clarifies what changed.
7. Write concise interface copy in plain language. Keep action names consistent across controls and resulting status messages. Explain failures and recovery steps specifically.
8. Capture before/after screenshots when the environment supports it; otherwise state that visual inspection was not available.

## Verification

- Run the relevant lint, type, build, and UI tests that exist in the project.
- Verify the target viewport sizes, text wrapping, image cropping, RTL/LTR behavior where relevant, focus visibility, contrast, and reduced-motion behavior.
- Check that the change did not alter protected business logic or user data.
- Compare the rendered result against the approved plan, not merely against successful compilation.
- Record commands, actual outcomes, screenshots or other evidence, skipped checks, and residual risks.
- A successful build does not prove visual correctness or runtime behavior.

## Stop conditions

Stop and request human direction if:

- the requested result requires scope expansion or a broad redesign;
- current behavior or source-of-truth assets cannot be identified;
- a change could affect business logic, user data, security, permissions, or external services;
- visual evidence conflicts with the written brief;
- required visual verification is unavailable for a high-impact change;
- any mandatory RAECS gate fails.

Never bypass a failed gate, silently change scope, claim an unperformed visual inspection, or merge/release without the required human authorization.

## Required handoff

Report separately:
- approved design plan and any revisions made during distinctiveness review;
- files and visual elements changed;
- behavior explicitly preserved;
- tests and visual checks actually performed;
- failed or skipped checks;
- remaining risks and the exact next approval needed.
