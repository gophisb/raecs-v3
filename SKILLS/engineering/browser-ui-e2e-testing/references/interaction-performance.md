# Interaction performance profiling

## Procedure

1. **Bound coverage.** Create a manifest of named user actions, expected visible results, and relevant requests/state changes. Include applicable desktop/mobile, keyboard, loading/error, permission, and large-data scenarios. Give each planned combination a scenario ID and explicit assertions; name exclusions. Route visits and test-file counts are inventory, not interaction coverage.
2. **Prepare the correct renderer.** Prefer the production-equivalent build when measuring production behavior. Use deterministic fixtures and verify build/fixture identity where the application has a version handshake. Confirm the connection and controls are ready before measuring.
3. **Measure bounded intervals.** Start tracing/profiling before the action and stop only after its visible outcome and required requests are asserted. Keep initial navigation separate from warm interactions. Define start/end boundaries explicitly and account for deferred background work before attributing traffic to an action.
4. **Collect evidence.** Save per-step traces/profiles, source-mapped hotspots when supported, screenshots of asserted states, status, and errors. Report instrumentation overhead, simulated delays, and mapping coverage. Close browser, tracing, profiler, and server resources on both success and failure.
5. **Report and calibrate.** Rank expensive steps with evidence links and include revision, fixture size, viewport, browser, collection mode, and planned/executed/failed/skipped counts. Separate mock/simulated, isolated live-service, and real-provider results. Report automation-to-assertion wall time as such; do not mislabel it as INP or per-keystroke latency.

## Measurement discipline

- Verify that the project already has a supported profiler or trace collector before claiming one exists. Compose existing primitives; do not invent helper names or assume upstream scripts are installed.
- Measure renderer main-thread long tasks and relevant script/layout/style work where instrumentation supports it.
- Attribute request/RPC counts, timing, or bytes only when the selected instrumentation can measure them reliably.
- Keep navigation and warm interactions separate because navigation/reload may reset document-scoped counters.
- Use paired comparable runs and an A/A control when practical. Match initial state, fixture, viewport, browser, and collection settings before comparing revisions.
- Start with report-only results. Add thresholds only after repeated same-machine baselines and documented variance.
- A single successful sample proves that collection and the scenario ran; it does not establish stable latency or a performance regression threshold.

## Completion criteria

Every measured step has valid boundaries, an asserted outcome, readable nonempty artifacts, and reconciled coverage counts. Report failed attempts and uncertainty. Never infer causation from a trace without accounting for instrumentation overhead, deferred work, and fixture-induced delays.
