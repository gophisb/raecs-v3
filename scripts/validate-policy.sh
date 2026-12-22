#!/usr/bin/env bash
# RAECS Policy Validator
set -euo pipefail
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
echo "  Validating RAECS_POLICY.yaml..."
command -v python3 >/dev/null 2>&1 || { echo "  python3 is required for policy validation" >&2; exit 1; }
python3 <<'PY'
import sys
from pathlib import Path
try:
    import yaml
except ImportError:
    print("  PyYAML is required: python3 -m pip install pyyaml", file=sys.stderr)
    sys.exit(1)
path = Path("RAECS_POLICY.yaml")
if not path.is_file():
    print("  RAECS_POLICY.yaml not found", file=sys.stderr); sys.exit(1)
try:
    p = yaml.safe_load(path.read_text())
except yaml.YAMLError as e:
    print(f"  YAML parse error: {e}", file=sys.stderr); sys.exit(1)
if not isinstance(p, dict):
    print("  Policy root must be a mapping", file=sys.stderr); sys.exit(1)
required = ["version","status","system","defcon","autonomy","clearance","scope","security","quality","learning","governance"]
missing = [k for k in required if k not in p]
if missing:
    print(f"  Missing required sections: {missing}", file=sys.stderr); sys.exit(1)
if p["version"] != "3.1.0" or p["status"] != "final":
    print("  Policy must declare version 3.1.0 and status final", file=sys.stderr); sys.exit(1)
defcon = p["defcon"]
if not isinstance(defcon, dict) or any(k not in defcon for k in range(1,6)):
    keys = {int(k) for k in defcon} if isinstance(defcon, dict) and all(str(k).isdigit() for k in defcon) else set()
    if keys != set(range(1,6)):
        print("  DEFCON levels 1-5 are required", file=sys.stderr); sys.exit(1)
security = p["security"]
for key in ("always_forbidden_files","forbidden_content","secret_handling","reporting"):
    if key not in security: print(f"  Missing security.{key}", file=sys.stderr); sys.exit(1)
for f in ("AGENTS.md","INVARIANTS.md","RAECS_POLICY.yaml",".env"):
    if f not in security["always_forbidden_files"]:
        print(f"  Missing protected file: {f}", file=sys.stderr); sys.exit(1)
learning = p["learning"]
if learning.get("mode") != "governed-propose-only":
    print("  learning.mode must be governed-propose-only", file=sys.stderr); sys.exit(1)
if learning.get("sources", {}).get("raw_transcripts") is not False:
    print("  Raw transcripts must be excluded from learning sources", file=sys.stderr); sys.exit(1)
admission = learning.get("admission", {})
required_admission = {"actionable","generalizable","non_obvious","provenance","objective_evidence","privacy_review","policy_conflict_check","human_approval"}
if not required_admission.issubset(set(admission.get("require", []))):
    print("  Learning admission criteria are incomplete", file=sys.stderr); sys.exit(1)
if admission.get("activation") != "human-only" or admission.get("automatic_activation") is not False:
    print("  Learning activation must remain human-only", file=sys.stderr); sys.exit(1)
proposals = learning.get("proposals", {})
if proposals.get("agent_self_approval") is not False or proposals.get("auto_merge") is not False or proposals.get("autonomous_governance_mutation") is not False:
    print("  Autonomous approval, merge, and governance mutation must be disabled", file=sys.stderr); sys.exit(1)
if learning.get("data", {}).get("active_request_mutation") is not False:
    print("  Learning must not mutate active requests", file=sys.stderr); sys.exit(1)
governance = p["governance"]
if governance.get("stop_the_line") is not True:
    print("  governance.stop_the_line must be true", file=sys.stderr); sys.exit(1)
print("  Policy structure: VALID")
print("  Version: 3.1.0 | Status: final")
print("  Learning controls: human approval, no raw transcripts, no auto-merge")
print("  DEFCON levels: 1-5")
PY
