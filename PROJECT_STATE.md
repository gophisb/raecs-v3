# RAECS Project State

status: RELEASE_READY
version: 3.1.0
baseline: engineering-governance
integration_branch: main
last_verified: 2026-12-24 (release gate 18/18 PASS on the committed tree)

## Current objective
Ship the v3.1.0 practical-hardening release: licensed, tested, adoptable,
with real evidence and enforced CI — then maintain the baseline through
governed PRs.

## System posture
- MIT license declared (LICENSE) and referenced from README and intent.
- Gate test suite of 74 tests: positive (every gate passes on a clean
  tree), negative (every gate fails closed when its contract is violated),
  end-to-end break tests (steps 2, 5, 15, 16 of the release gate),
  scope-check regressions, adoption tests, and workflow structure tests.
- `scripts/init.sh` adopts RAECS into an existing Git repository with one
  command and smoke-tests the core gates in the target.
- `scripts/evidence-chain.sh` and `scripts/consensus-gate.sh` restored and
  wired into the 18-step release gate; the chain has real linkage
  verification (tamper, deletion, malformed, stale detection).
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
See OPLOG/2026-12.log for stages 1–5 activity.

## SLO metrics
- mission_success_rate: not_measured
- regression_rate: not_measured
- scope_violations: 1 (RAECS_INTENT.yaml boundary update awaiting human merge)
- invariant_violations: 0

## Release evidence
EVALS/RELEASE-VERIFICATION.md records the 2026-12-24 verification;
EVALS/EVIDENCE_CHAIN.sha256 carries the local tamper-evident chain.
