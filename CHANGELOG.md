# CHANGELOG

## Unreleased — adoption and scanner hardening
- Removed the security scanner's dependency on the optional `file` utility.
  Text scanning now uses `grep -I` so binary files are ignored without
  silently skipping the scan when a helper is missing.
- Hardened `scripts/init.sh`: existing root files (including `AGENTS.md`),
  governance records, scripts, skills, and workflows are preserved by default.
  Existing `RAECS_INTENT.yaml` causes a safe refusal; `--force` is the
  explicit overwrite path. Removed broad cleanup and chmod operations on the
  target scripts directory.
- Added adoption regressions for preserving existing agent instructions and
  refusing to replace an existing project intent manifest.
- Replaced stale integration notes and documented the distinction between
  local static-analysis warnings and successful CI execution.

- [2026-09-07T18:57:49Z] [RAECS-SMOKE] release baseline smoke test

## Unreleased — review stage 4 remediation (2026-12-24)
- Made evidence-chain verification fail closed: missing and stale chains now
  exit 1. The release gate verifies only (it no longer records/blesses the
  current evidence state); refreshing the chain is an explicit operator action
  via `make evidence`. The generated objective-evidence outputs are excluded
  from the freshness snapshot (steps 13–14 still verify them), the chain file
  is now tracked instead of gitignored, and an optional external head anchor
  (`RAECS_EVIDENCE_CHAIN_EXPECTED_HEAD`) is supported and wired in CI via a
  repository variable.
- Protected the judging machinery itself: `git-integrity.sh` now treats the
  release gate, evidence/consensus/scope and other security scripts, the test
  suite, workflows, `.gitignore`, and `Makefile` as protected paths requiring
  governance approval; added `.github/CODEOWNERS` and read-only CI token
  permissions.
- Required `LICENSE` to be present: added it to the step-18 release-file list
  and to the new `required_present_paths` intent field enforced by
  `scope_check.py`, so deleting a required file fails even when its path is
  otherwise allowed.

- Replaced self-asserted governance approval with a signed approval record:
  `git-integrity.sh` now verifies a detached SSH signature over
  `EVALS/GOVERNANCE-APPROVAL.md` against `EVALS/governance-allowed-signers`
  (optional hash pin via `RAECS_GOVERNANCE_ALLOWED_SIGNERS_SHA256`) and fails
  closed otherwise; the `RAECS_GOVERNANCE_APPROVED` environment bypass is
  removed. The stage-8 demonstration key must be replaced by the reviewer's
  own key before production reliance (see RUNBOOK).

## 3.1.0 — 2026-12-24
- **Release v3.1.0**: version markers aligned across policy, validators,
  gate banners, and documentation per `DECISIONS/ADR-20261224-001`;
  annotated tag `v3.1.0`. Added `Makefile` developer commands
  (`make test|gate|lint|scan|evidence|status|export|init`) and wired the
  Makefile into `scripts/init.sh` adoption. Updated `PROJECT_STATE.md`
  and `TASK_LEDGER.md` to reflect delivered stages 1–5.
- Upgraded `.github/workflows/raecs.yml`: full-history checkout so
  `scope_check` resolves bases without guessing, concurrency cancellation
  per ref, and a `Collect evidence` + `Upload evidence artifact` pair that
  runs `if: always()` — failed gates keep their evidence too.
- Added an unconditional `bash -n` syntax pass for every tracked shell
  script to `static-analysis.sh` (works even where shellcheck is absent).
- Documented branch-protection setup (UI + `gh` CLI) in `RUNBOOK.md`.
- Added deliberate end-to-end gate-breaking tests: a tampered evidence
  chain must fail the gate at step 15, and a withdrawn governance approval
  must fail it at step 16 through the consensus control. Added structural
  tests for the workflow itself (`test_workflow.py`). Suite: 74.
- Declared `.github/workflows/` in `RAECS_INTENT.yaml`.
- Restored `scripts/evidence-chain.sh` and `scripts/consensus-gate.sh`,
  which had been removed as obsolete while `RAECS_POLICY.yaml` still listed
  "triple consensus" and "evidence chain" as required before release.
  The evidence chain was rewritten so `record` and `verify` agree: entries
  are hash-linked to the previous entry and to a digest of the current
  evidence set, and `verify` now detects tampering, removed entries, and
  stale evidence (the upstream formats were incompatible, so `verify`
  could never validate a recorded chain).
- Wired both gates into the release gate as steps 15–16 (now 18 steps);
  `status-report.sh` prints the chain's real status line.
- `evidence-export.sh` now bundles the evidence chain with the audit
  package; the chain file itself is generated state (gitignored).
- Populated real evidence: initialized the chain, recorded operational
  entries in `OPLOG/2026-12.log`, and replaced `EVALS/RELEASE-VERIFICATION.md`
  with a truthful record including what was NOT run (deep secret scanning,
  external notarization).
- Added `scripts/tests/test_evidence_consensus.py` (8 tests). Suite: 66.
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
