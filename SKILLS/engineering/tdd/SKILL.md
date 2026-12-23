---
name: tdd
description: Test behaviour through agreed public interfaces using a red-green-refactor loop.
source: Adapted from Matt Pocock, mattpocock/skills at 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Test-driven development — RAECS adaptation

## Entry conditions
- Read `AGENTS.md`, `INVARIANTS.md`, `RAECS_POLICY.yaml`, the task, and relevant ADRs.
- Confirm the task scope and acceptance criteria.
- Agree the public test seam(s) with the human when the seam or expected behaviour is ambiguous.
- Never change protected governance files to make a test pass.

## Loop
1. Choose one observable behaviour and one public seam.
2. Add the smallest test that demonstrates the missing or incorrect behaviour.
3. Run it and capture the failing result (red).
4. Implement only what is needed for that behaviour.
5. Run the focused test (green), then relevant regression checks.
6. Refactor only while tests remain green.
7. Record commands, outcomes, and evidence; do not claim tests that were not run.

## Test quality
- Assert externally observable behaviour, not private implementation details.
- Derive expected values from an independent specification, fixture, or known-good example.
- Keep mocks faithful to documented dependency contracts; prefer contract tests where practical.
- Avoid tautological assertions and tests that merely prove the test setup.
- Work in vertical slices, not a large batch of speculative tests.

## RAECS gates
Before checkpoint/commit, run applicable invariant, health, security, and project test gates. A failed mandatory gate blocks the checkpoint. Record justified skips as skips, never as passes.
