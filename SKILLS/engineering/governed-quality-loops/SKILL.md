---
name: governed-quality-loops
description: Use quality-loop orchestrators such as Pyqual only as bounded, non-authoritative analyzers under RAECS scope, sandbox, and human-approval controls.
---

# Governed quality loops — RAECS adaptation

## Status and authority

This is an optional integration procedure, not a mandatory dependency or an enforcement authority. RAECS policy, agent rules, invariants, task scope, and mandatory gates always take precedence. This skill grants no permission.

Pyqual is an external orchestration tool. It may collect metrics, invoke configured commands, repeat pipeline stages, and optionally invoke LLM-backed repair workflows. Treat every configured stage as executable code, not as harmless YAML.

The PyPI project currently identifies itself as **Alpha**. The latest release observed during this integration review was **0.1.152** (2026-10-18); PyPI showed no provenance attestation for its release files. This is a time-bound audit observation, not a permanent claim. Re-check the package, release, source, dependencies, license, and provenance before every adoption or version change.

## Approved initial use

1. Start in **observe-only** mode. Inspect the repository, task contract, current diff, tool configuration, and available test commands before invoking anything.
2. If Pyqual is evaluated, use a disposable clone/worktree and an isolated environment. Do not install it into the target project's runtime or development dependency set merely to try it.
3. Pin the exact reviewed version and verify package hashes against the package index. Record the source/release URL, version, hashes, dependency audit, environment, and date. Absence of provenance must remain an explicit residual risk.
4. Disable network access, credentials, inherited secrets, host mounts, and access to unrelated repositories. Use the RAECS sandbox when available; if the required isolation is unavailable, stop at static review and do not execute the pipeline.
5. Allow only explicitly reviewed, read-only analysis commands and approved tests. Each command must be fixed, scoped, time-limited, and recorded. Treat tests as executable code too.
6. Begin with a single iteration and report-only failure behavior. A dry run previews configured stages; it is not evidence that the stages themselves are safe or that checks passed.
7. Keep results as advisory evidence. RAECS independently validates changed paths, task acceptance criteria, invariants, security, tests, and artifact integrity.

## Prohibited by default

Do not enable or invoke the following in the initial integration:

- LLM-backed auto-fix or refactor stages, including `mcp-fix`, `mcp-refactor`, or fixer plugins.
- Arbitrary shell stages, dynamically generated commands, unreviewed plugins, or configuration supplied by an untrusted contributor.
- Network access, remote MCP endpoints, model APIs, external telemetry, or transmission of source code/logs to third parties.
- Docker service startup, persistent background services, bulk execution across repositories, or parallel runs.
- Automatic ticket synchronization or writes to GitHub Issues.
- Automatic dependency installation/upgrades, threshold tuning, configuration rewrites, commits, pushes, merges, or releases.
- Access to secrets, production data, governance files, or files outside the task's approved paths.

## Future repair workflow — separate approval required

Pyqual must not directly own the write path. If a later task explicitly authorizes repair:

1. RAECS records a reproducible finding, expected behavior, acceptance criteria, task base SHA, and exact allowed paths.
2. RAECS creates an isolated task branch/worktree and grants the repair worker only the minimum required files and tools.
3. The repair worker proposes a patch; no direct write to the protected working tree, default branch, or governance files.
4. RAECS checks project-level `allowed_paths` **and** the task-specific scope contract. Project allowlisting alone is insufficient.
5. Independent tests, security checks, invariant checks, diff review, and regression checks run after the patch. A failed, unavailable, or inconclusive check blocks promotion.
6. A human reviews the complete diff and evidence and explicitly approves any merge or release.

Limit retries, runtime, and cost. Stop on scope drift, repeated failure, unexpected file changes, secret exposure, network use, or disagreement between tool output and independent verification.

## Required evidence record

For each evaluation, record:

- tool and exact version; package/source URLs; hashes; license and dependency/provenance findings;
- isolated environment and sandbox/network posture;
- exact configuration and commands executed (never secret values);
- base SHA, allowed paths, changed-path report, and task acceptance contract;
- per-stage exit status, timeouts, metrics, test output, and artifacts;
- independent RAECS verification results, limitations, and human decision.

Never translate a Pyqual "pass" into an RAECS release approval. A quality-loop result is one evidence input only.

## Exit criteria for broader adoption

Do not promote beyond observe-only evaluation until a dedicated review demonstrates: reproducible installation, acceptable supply-chain risk, deterministic stage behavior, enforced task-level scope, network isolation, bounded retries/cost, secret redaction, tamper-evident evidence, and successful adversarial tests. Any implementation that changes policy, invariants, agent permissions, or release authority requires the normal ADR and explicit human approval.
