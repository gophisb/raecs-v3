# CHANGELOG

- [2026-09-07T18:57:49Z] [RAECS-SMOKE] release baseline smoke test

## 3.1.0-dev — 2026-12-24
- Added `scripts/init.sh`: one-command adoption that copies the governance
  baseline into an existing Git repository, generates a project intent
  manifest, resets the approval record to pending, wires the allowlist,
  and smoke-tests policy/intent/health/security gates. Covered by
  `scripts/tests/test_init.py`.
- Added the MIT LICENSE and declared it in README and RAECS_INTENT.yaml.
- Added a full gate test suite (`scripts/tests/test_gates_positive.py`,
  `scripts/tests/test_gates_negative.py`, `scripts/tests/_fixtures.py`):
  every gate must pass on a clean tree, and every gate must fail closed
  when its contract is violated.
- Fixed `scripts/status-report.sh` to handle a missing
  `scripts/evidence-chain.sh` gracefully instead of leaking a raw shell
  error, and to exit non-zero when intent or role checks are invalid.

## 3.0.0 — 2026-09-07
- Established the final RAECS v3.0 governance baseline.
- Added machine-readable policy, agent rules, invariants, architecture, runbook, task ledger, ADR/AAR templates, and release evaluation.
- Hardened verification and checkpoint scripts for fail-closed behavior.

## Integration branch — 2026-12-22
- Added 22 curated RAECS engineering skills and a skill-routing guide.
- Added a source audit classifying all 39 upstream skill files at a pinned commit; 24 are represented by adaptations and 15 are deferred or excluded.
- Preserved the original constitution and root governance controls.
- Recorded MIT attribution and license notice.
- Validation is pending; this is not a release or main-branch merge.
