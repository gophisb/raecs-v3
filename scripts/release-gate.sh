#!/usr/bin/env bash
# RAECS v3.0 release gate — all final-baseline checks
set -euo pipefail
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
echo "RAECS v3.0 RELEASE GATE"
echo "1/16 requirements traceability"
bash scripts/requirements-check.sh
echo "2/16 policy validation"
bash scripts/validate-policy.sh
echo "3/16 health"
bash scripts/health-check.sh
echo "4/16 intent validation"
bash scripts/intent-check.sh
echo "5/16 project + immutable task-path scope enforcement"
python3 scripts/scope_check.py
echo "6/16 scope enforcement regression tests"
python3 -m unittest discover -s scripts/tests -p 'test_*.py' -v
echo "7/16 permissions validation"
bash scripts/permissions-check.sh
echo "8/16 sandbox preflight"
bash scripts/sandbox-preflight.sh
echo "9/16 artifact integrity"
bash scripts/artifact-integrity.sh
echo "10/16 deep secret audit"
bash scripts/secrets-audit.sh
echo "11/16 dependency audit"
bash scripts/dependency-audit.sh
echo "12/16 invariants"
bash scripts/verify-invariants.sh --report
echo "13/16 objective evidence"
bash scripts/objective-evidence.sh
echo "14/16 objective evidence verification"
bash scripts/verify-objective-evidence.sh
echo "15/16 status report"
bash scripts/status-report.sh
echo "16/16 governance consistency"
python3 - <<'PY'
from pathlib import Path
required = ["AGENTS.md","INVARIANTS.md","RAECS_POLICY.yaml","RAECS_INTENT.yaml","RAECS_ROLES.yaml","RAECS_EXECUTABLES_ALLOWLIST.txt","PROJECT_STATE.md","TASK_LEDGER.md","ARCHITECTURE.md","RUNBOOK.md","CHANGELOG.md"]
missing = [p for p in required if not Path(p).is_file()]
if missing:
    raise SystemExit(f"Missing release files: {missing}")
policy = Path("RAECS_POLICY.yaml").read_text()
for marker in ("version: \"3.0.0\"", "status: final", "stop_the_line: true"):
    if marker not in policy:
        raise SystemExit(f"Policy marker missing: {marker}")
print("  ✓ final governance markers present")
PY
echo "RAECS v3.0 RELEASE GATE: PASS"
