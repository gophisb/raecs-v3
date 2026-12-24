# Run Inspector and execution evidence

Use this procedure when a task requires evidence about a run, execution, decision, receipt, or audit event.

1. Identify the exact requested run/execution and the authoritative source that should contain its evidence.
2. Prepare the browser session using the project's existing authentication and mock/service setup. Do not assume session state is shared between tabs or browser contexts.
3. Open the inspector through the product's visible, supported navigation or the project's documented test helper. Do not assume a helper, selector, or route exists without checking the repository.
4. Verify the rendered run and execution identity, then verify that the selected receipt/decision detail is present and corresponds to that identity.
5. Count a match only when the rendered identity is unambiguous and the selected evidence is actually visible. A requested URL, history row, DOM hint, or guessed identifier alone is insufficient.
6. Preserve the caller's page, draft, and unrelated session state. Close only resources created by the inspection attempt.
7. Report missing, ambiguous, stale, or inconsistent evidence explicitly. Never manufacture a receipt, decision cursor, transcript key, audit event, or identity to make the inspection appear complete.

## Completion criteria

The captured inspector state identifies the requested run/execution unambiguously and shows the corresponding selected evidence. State any missing fields or limitations. Inspector evidence does not repair absent source-of-truth records.
