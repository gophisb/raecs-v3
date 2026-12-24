# Visual proof

## UI stress test

Use a stress-test gallery when a change materially affects layout, component structure, interaction states, or multiple visual variants. Do not create a gallery for a trivial copy/icon edit when focused proof is clearer.

1. Derive examples from the affected components and data contracts. Include relevant normal, loading, empty, error, unavailable, permission, selected, expanded, long-text, and dense-content states. Show mutually exclusive states separately. Mark proposed or unsupported states as such.
2. Build one browser-openable overview with stable example IDs, concise state labels, and enough context to understand each example. Prefer real components with deterministic fixtures. Label static or approximate renderings and link to the running interface for interactions they cannot reproduce.
3. Give each example a labeled feedback field. Preserve feedback across refreshes using a gallery-specific key and stable IDs. Provide an export of example IDs, state labels, and comments for review.
4. Reuse the same gallery and IDs through iterations so comparisons remain meaningful. Apply feedback to the implementation and gallery together.
5. Before asking for feedback, inspect the rendered examples at relevant viewport sizes and verify feedback persistence/export. Report unsupported states and preview limitations.
6. Store generated galleries as task-owned artifacts by default; do not commit them unless explicitly required.

A gallery supports design feedback; focused browser tests remain necessary for behavior proof.

## Before/after capture

- Capture before and after from the same relevant viewport, browser configuration, fixture data, and comparable UI state.
- For every changed or newly added loading, empty, or error state, capture the actual rendered state including its user-facing copy.
- Wait for fonts, images, layout, and animations to settle. Disable animation only when the capture method supports it and the state being proved is not animation-dependent.
- Record viewport dimensions, device scale factor when relevant, browser, app revision, fixture/scenario ID, and capture timestamp.
- Capture the page and any element crops from the same frame when pixel-level comparison matters. Do not claim two separately captured crops are same-frame evidence.
- Inspect the actual images for clipping, overflow, contrast, alignment, text wrapping, image crop, focus visibility, RTL/LTR behavior, and content completeness.
- Keep clean captures separate from annotated copies. Annotations must not obscure the underlying evidence.
- If screenshots or recording cannot be produced, state the limitation; do not substitute a successful test assertion and call it visual proof.

## Recording

A recording should validate a defined scenario, not merely demonstrate a happy path.

- Use a deterministic fixture and interact through stable accessible/user-facing selectors.
- Assert the visible outcome and relevant request/state before adding any capture pause for readability.
- If the recording shows unexpected behavior or capture tooling fails, stop, investigate, add or update a regression test when appropriate, and record a new attempt without deleting the failed one.
- Inspect the finalized video and confirm that the requested content is visible and legible. Preserve raw evidence when a separate editing/rendering stage is used.

## Completion criteria

Visual proof is complete only when the requested states were captured, inspected, and matched against the intended result. List missing states, viewport limitations, and any approximations explicitly.
