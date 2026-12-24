---
name: browser-ui-e2e-testing
description: Browser end-to-end testing, visual proof and recordings, interaction performance audits, and execution-inspector evidence.
---

# Browser UI E2E Testing — RAECS skill

## Purpose

Prove browser-visible behavior and appearance with bounded, reproducible tests and inspectable evidence. Use the smallest proof method that covers the change. This skill is a procedure, not a permission grant.

## Preconditions

- Read the project instructions, invariants, architecture, test policy, current package scripts, and relevant ADRs.
- Identify the changed route/component, user-visible scenario, expected result, and explicit test boundary.
- Inspect existing test fixtures, browser harnesses, artifact conventions, and CI ownership before adding tools or scripts.
- Preserve shared installs, user data, existing artifacts, and unrelated work.
- Do not add dependencies, change test infrastructure, access production data, or use live provider/Gateway credentials without explicit approval.

## Proof selection

Choose and record a scenario ID and proof boundary for each meaningful change:

- **Unit/component test:** isolated rendering, state mapping, formatting, or a local interaction.
- **Browser E2E:** routing, application boot, authentication/session handshakes, cross-component interactions, browser persistence, and complete user flows.
- **Visual proof:** any appearance change, responsive layout change, image/crop change, or altered loading, empty, error, permission, selected, or expanded state.
- **Interaction profile:** a user-visible responsiveness or performance concern with measurable start/end boundaries.
- **Execution inspector proof:** a request to verify a run, execution, decision, receipt, or audit detail.

Do not use a test-file count or route-visit count as a substitute for scenario coverage. Name excluded states and explain why they are out of scope.

## Fixtures and environment

1. Prefer deterministic synthetic fixtures and the project's existing mock server or browser harness.
2. Define every response needed by the scenario; avoid fixtures that silently fall through to real services.
3. Install mocks before navigation or application boot so initial requests are controlled.
4. Match the tested build and fixture identity when the application has build/version handshakes.
5. Separate mock/simulated results from isolated live-service results. Live Gateway, provider, account, or production credentials require explicit, scoped authorization.
6. Do not alter or reset shared installations, browser profiles, databases, or persistent user state merely to make a test pass.

## Exercise behavior

- Drive the interface through visible controls and accessible roles/names, not private implementation shortcuts unless the test explicitly targets them.
- Assert both the visible result and relevant network/API/Gateway requests or state transitions.
- Wait for observable conditions and asserted outcomes, not arbitrary sleeps.
- Cover keyboard operation, focus, narrow/wide viewports, RTL/LTR where applicable, long content, and relevant loading/error/empty/permission states.
- Preserve failing assertions and diagnostic evidence. Investigate unexpected behavior at the product or fixture boundary before replaying; do not delete or weaken a failing assertion to obtain a pass.
- A passing browser test does not prove visual correctness unless the rendered output was inspected.

## Visual proof

For appearance changes, capture and inspect before/after evidence at relevant viewports. For each changed or newly introduced loading, empty, or error state, capture the actual rendered state and its copy. Include relevant success, unavailable, permission, selected, and expanded states when affected.

For substantial layout/component changes or multi-state design feedback, use the [UI stress-test procedure](references/visual-proof.md#ui-stress-test). For small copy/icon changes, use focused captures when a gallery would add no value.

Use deterministic data and the real component where feasible. Label static approximations and unsupported states. Inspect screenshots rather than merely checking that files exist. Record viewport, browser, build/revision, fixture, and capture limitations. A recording is validation evidence, not merely a demo; stop and investigate if it reveals unexpected behavior.

## Interaction performance

For slowness or responsiveness audits, read [interaction profiling](references/interaction-performance.md) before selecting the build, fixtures, and measurement boundaries.

Measure named actions with explicit start/end points and asserted visible outcomes. Separate navigation from warm interactions. Report instrumentation overhead, simulated latency, fixture size, browser/viewport, and skipped scenarios. Treat one successful sample as proof that collection and behavior worked—not as a stable performance baseline or a Core Web Vital.

Begin with report-only measurements. Introduce timing gates only after repeated comparable runs on a controlled environment.

## Execution and decision evidence

For run/execution/decision inspection, read [Run Inspector evidence](references/run-inspector.md). Verify the rendered identity and selected receipt/decision evidence; do not infer identity from a requested URL or fabricate missing receipts, IDs, or audit records. Report missing or ambiguous evidence explicitly.

## Artifacts and retention

- Allocate a unique, task-owned artifact directory for each attempt using the project's existing helper or documented convention.
- Keep report, screenshots, recordings, traces, profiles, and errors together with distinct stage names and revision identifiers.
- Preserve both failed and successful attempts. Never clear a shared artifact parent or overwrite previous evidence.
- Clean up only exact task-owned directories after review and only when retention policy permits.
- Close browser, tracing, profiling, and server resources on success and failure.
- Link each reported result to its evidence location. If capture is blocked, state that separately from behavior-test results.

## Running tests

Discover the current test commands and target suite from the project's package manifest, test policy, and CI workflows. Adapt the command to the repository; never copy an upstream project's command, file path, helper name, or fixture API and assume it exists here.

## Completion report

Report separately:
- scenario IDs and proof boundaries;
- commands and actual outcomes;
- passed, failed, skipped, and untested scenarios;
- visual captures/recordings actually inspected and their locations;
- performance measurements and their limitations;
- mock versus live-service coverage;
- failed attempts retained, residual risks, and required human decisions.

Never claim a test, screenshot review, recording inspection, performance measurement, or live-service validation that was not performed. A successful build or behavior assertion alone does not prove visual correctness.
