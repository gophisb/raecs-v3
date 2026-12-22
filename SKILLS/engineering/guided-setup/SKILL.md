---
name: guided-setup
description: Guide a human through setup, provisioning, dashboard, credential, or cutover steps that require their direct action.
source: Adapted from Matt Pocock's wizard workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Guided setup — RAECS adaptation

Use when a workflow contains steps only a human can perform, such as account authorization, dashboard configuration, device confirmation, or a controlled cutover.

## Procedure

1. Inspect repository instructions and configuration before asking the user to repeat known details.
2. Divide the procedure into small, numbered stages. For each stage state its purpose, exact location, action, expected result, and safe exit.
3. Identify values that are not secrets and where they belong.
4. For credentials, direct the user to enter them only into the approved provider interface or secret manager. Never ask them to paste secret values into chat, terminal output, tickets, or logs.
5. Complete one stage at a time when the next stage depends on the result. Ask the user to confirm the visible outcome before continuing.
6. After each stage, verify the state through a non-secret indicator where possible.
7. Finish with a concise record of completed stages, outstanding stages, and rollback or recovery steps.

## Guardrails

- Do not automate or script a human-only step unless the user explicitly requests a repeatable automation and its risks are reviewed.
- Never print, echo, store, commit, or request passwords, API keys, tokens, private keys, recovery codes, or session cookies.
- Do not write to production, change permissions, rotate credentials, or perform cutover without explicit approval.
- Make no claim that a stage succeeded until the user or a reliable system result confirms it.
- Prefer reversible, idempotent actions. Stop if the expected screen or result differs.
