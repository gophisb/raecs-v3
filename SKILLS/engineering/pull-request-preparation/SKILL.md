---
name: pull-request-preparation
description: Prepare a concise, evidence-backed pull request description and merge-risk assessment for a reviewed change.
source: Adapted from Matt Pocock's PR-writing workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Pull request preparation — RAECS adaptation

## Preconditions
Confirm the base and head refs, task/spec, actual diff, review findings, and verification results. If any are unavailable, state that limitation.

## Required sections
- **Summary:** smallest useful view of the behaviour or architecture change (flow, tree, or concise diff sketch).
- **Evidence:** actual before/after output, tests, screenshots, or other reproducible proof. Never fabricate evidence.
- **Merge danger:** one-way or two-way change, compatibility concerns, rollback path.
- **Blast radius:** affected modules, users, data, and integrations.
- **Checks:** passed, failed, skipped, and unavailable checks listed separately.

Use repository domain terms and keep prose brief. Preserve issue references and closing keywords supplied by the user.

## Guardrails
Writing a PR body does not authorize creating, publishing, approving, or merging a PR. Human authority controls merge and release.
