# RAECS Project State

status: HARDENING_IN_PROGRESS
version: 3.1.0
baseline: engineering-governance
integration_branch: main
last_verified: 2026-12-24 (v3.1.0 release gate 18/18 PASS; review stage-4 remediation pending re-attack)

## Current objective
Prove RAECS reliability against an untrusted in-tree agent (SANAD model):
signed governance approval replaces self-assertion, then re-run the attack
matrix before any new release claim. No new capabilities beyond proof.

## System posture
- MIT license declared (LICENSE) and referenced from README and intent.
- Gate test suite of 82 tests: positive (every gate passes on a clean
  tree), negative (every gate fails closed when its contract is violated),
  end-to-end break tests (steps 2, 5, 15, 16 of the release gate),
  scope-check regressions, adoption tests, and workflow structure tests.
- `scripts/init.sh` adopts RAECS into an existing Git repository with one
  command and smoke-tests the core gates in the target.
- `scripts/evidence-chain.sh` and `scripts/consensus-gate.sh` restored and
  wired into the 18-step release gate; verification is fail-closed
  (tamper, deletion, malformed, missing, and stale all exit 1), the release
  gate verifies without recording, the chain file is tracked, and an
  optional external head anchor is supported.
- Gate machinery is protected: `git-integrity.sh` requires governance
  approval for changes to the release gate, evidence/consensus/scope
  scripts, tests, workflows, `.gitignore`, and `Makefile`; CI runs with a
  read-only token and `.github/CODEOWNERS` routes those paths to the owner.
- `LICENSE` is a required-present path: deleting it fails scope enforcement
  and the step-18 release-file check even though the path remains allowed.
- Governance approval is signed: `git-integrity.sh` verifies a detached SSH
  signature over the approval record and fails closed otherwise (no env
  bypass). The stage-8 demonstration key must be rotated to the reviewer's
  own key — with fingerprint pinned out of band — before production reliance.
- CI uploads a `raecs-evidence-*` artifact on every run, including failed
  gates (`if: always()`); branch-protection guidance lives in RUNBOOK.md.
- Evidence populated truthfully: OPLOG stage records, initialized evidence
  chain, and a release-verification record that also lists what was NOT
  run (deep secret scanning, external notarization).
- Version markers aligned at 3.1.0 across policy, validators, banners,
  and documentation (ADR-20261224-001).
- Root governance semantics (autonomy levels, approvals, invariants)
  unchanged from the v3.0.0 baseline.

## Operational log
See OPLOG/2026-12.log for stages 1–5 activity and the review stage-4 entry.

## SLO metrics
- mission_success_rate: not_measured
- regression_rate: not_measured
- scope_violations: 1 (RAECS_INTENT.yaml boundary update awaiting human merge)
- invariant_violations: 0

## Release evidence
EVALS/RELEASE-VERIFICATION.md records the 2026-12-24 verification;
EVALS/EVIDENCE_CHAIN.sha256 carries the local tamper-evident chain.
