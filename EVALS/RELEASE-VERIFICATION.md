# Release Verification Record

- Release: RAECS v3.1.0-dev (development checkpoint)
- Baseline: v3.0.0 governance plus stages 1–3 practical hardening
- Verification date: 2026-12-24
- Verification host: Linux, Python 3.13, Git 2.47, ShellCheck 0.10.0
- Scope: the governance package itself (no application source in this baseline)

## Checks performed — 2026-12-24

| Check | Result | Notes |
|---|---|---|
| `bash scripts/validate-policy.sh` | PASS | version 3.0.0, status final, DEFCON 1–5 |
| `bash scripts/health-check.sh` | PASS | all required files, executables, directories |
| `bash scripts/intent-check.sh` | PASS | manifest structure valid |
| `bash scripts/permissions-check.sh` | PASS | roles and separation-of-duties valid |
| `bash scripts/requirements-check.sh` | PASS | REQ-001…REQ-008 traceable |
| `bash scripts/security-scan.sh` | PASS | after correcting persistence-pattern false positives (see CHANGELOG) |
| `bash scripts/static-analysis.sh` | PASS | shellcheck 0.10.0, bandit (medium+), semgrep security-audit |
| `bash scripts/secrets-audit.sh` | PASS (partial) | gitleaks/trufflehog **not installed — deep scanning NOT RUN** locally |
| `bash scripts/dependency-audit.sh` | PASS | no application manifest in baseline |
| `bash scripts/sandbox-preflight.sh` | PASS | user/mount/pid/network namespaces available |
| `bash scripts/artifact-integrity.sh` | PASS | SHA-256 create/verify roundtrip |
| `bash scripts/verify-invariants.sh --report` | PASS | INV-U001…INV-G001 hold; no application invariants applicable |
| `bash scripts/objective-evidence.sh` + `verify` | PASS | evidence hash matches verification log |
| `bash scripts/evidence-chain.sh record` + `verify` | PASS | chain initialized; linkage verification active |
| `bash scripts/consensus-gate.sh` | PASS | security scan + git integrity + static analysis agree |
| `bash scripts/status-report.sh` | PASS | intent valid, roles valid, evidence chain current |
| `python3 -m unittest discover -s scripts/tests` | PASS | 66 tests (positive, negative, scope, init, evidence, consensus) |
| `bash scripts/release-gate.sh` | PASS | 18-step gate, including the nested full test suite |
| `python3 scripts/scope_check.py` | PASS (committed tree) | against `origin/main` the only denied path is `RAECS_INTENT.yaml` — a boundary change that requires human merge authority, by design |

## Not run / limitations

- **Deep secret scanning (gitleaks, trufflehog): NOT RUN** on this host — install them in CI for full coverage; `secrets-audit.sh` degrades to a partial pass by design.
- **External notarization of the evidence chain: NOT RUN** — the local chain is tamper-evident against edits and deletions, but a fresh clone starts uninitialized; external notarization remains optional per `evidence-chain.sh`.
- **Application build/test: not applicable** — this baseline contains no application source or `package.json`.

## Result

**RAECS v3.1.0-dev governance package: PASS**, pending human merge of the
`RAECS_INTENT.yaml` boundary update (LICENSE, CHANGELOG, .gitignore) recorded
in `OPLOG/2026-12.log` and the CHANGELOG 3.1.0-dev entries.
