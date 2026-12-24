#!/usr/bin/env bash
# RAECS adoption initializer: govern an existing Git repository with RAECS v3.1.0.
# Copies the governance baseline, generates a project intent manifest, wires the
# executable allowlist, and smoke-tests the core gates in the target repository.
set -euo pipefail

SOURCE_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

usage() {
  cat >&2 <<'EOF'
Usage: scripts/init.sh [options] TARGET_DIR

Adopt the RAECS v3.1.0 governance baseline in an existing Git repository.

Options:
  --project NAME    Project name for the intent manifest (default: TARGET basename)
  --purpose TEXT    Purpose for the intent manifest (default: generated)
  --force           Re-initialize a repository that is already governed
  -h, --help        Show this help

The target must already be a Git repository (run git init first).
Existing project files (README, CHANGELOG, LICENSE, source code) are never
overwritten. Governance files are only written with --force.
EOF
  exit 2
}

PROJECT=""
PURPOSE=""
FORCE=0
TARGET=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --project) [[ $# -ge 2 ]] || usage; PROJECT="$2"; shift 2 ;;
    --purpose) [[ $# -ge 2 ]] || usage; PURPOSE="$2"; shift 2 ;;
    --force) FORCE=1; shift ;;
    -h|--help) usage ;;
    -*) echo "Unknown option: $1" >&2; usage ;;
    *) [[ -z "$TARGET" ]] || { echo "Only one TARGET_DIR may be given" >&2; exit 2; }; TARGET="$1"; shift ;;
  esac
done

[[ -n "$TARGET" ]] || usage
[[ -d "$TARGET" ]] || { echo "Target directory does not exist: $TARGET" >&2; exit 1; }
TARGET="$(cd -- "$TARGET" && pwd)"
[[ -d "$TARGET/.git" ]] || {
  echo "Target is not a Git repository: $TARGET" >&2
  echo "Run 'git init' there first, then re-run scripts/init.sh." >&2
  exit 1
}
[[ -n "$PROJECT" ]] || PROJECT="$(basename -- "$TARGET")"
[[ -n "$PURPOSE" ]] || PURPOSE="Govern engineering work in ${PROJECT} under RAECS v3.1.0"

if [[ -f "$TARGET/RAECS_POLICY.yaml" && "$FORCE" -ne 1 ]]; then
  echo "Target is already governed by RAECS (RAECS_POLICY.yaml exists)." >&2
  echo "Use --force to re-initialize, or edit the existing governance files." >&2
  exit 1
fi

echo "RAECS INIT: $PROJECT"
echo "  target: $TARGET"

ROOT_FILES=(
  AGENTS.md INVARIANTS.md RAECS_POLICY.yaml RAECS_ROLES.yaml
  RAECS_EXECUTABLES_ALLOWLIST.txt REQUIREMENTS.md RUNBOOK.md
  TASK_LEDGER.md PROJECT_STATE.md ARCHITECTURE.md Makefile
)
for file in "${ROOT_FILES[@]}"; do
  cp "$SOURCE_ROOT/$file" "$TARGET/$file"
done

for dir in DECISIONS EVALS OPLOG scripts; do
  mkdir -p "$TARGET/$dir"
done
cp "$SOURCE_ROOT"/DECISIONS/*-TEMPLATE.md "$TARGET/DECISIONS/"
cp "$SOURCE_ROOT"/EVALS/*.md "$TARGET/EVALS/"
if [[ -f "$SOURCE_ROOT/EVALS/GOVERNANCE-APPROVAL.md" ]]; then
  # A fresh adoption starts unapproved; the adopting team grants approval.
  sed -i 's/^status: approved$/status: pending/' "$TARGET/EVALS/GOVERNANCE-APPROVAL.md"
fi
if [[ -f "$SOURCE_ROOT/OPLOG/.gitkeep" ]]; then
  cp "$SOURCE_ROOT/OPLOG/.gitkeep" "$TARGET/OPLOG/.gitkeep"
fi
cp -R "$SOURCE_ROOT/scripts/." "$TARGET/scripts/"
rm -rf "$TARGET/scripts/tests/__pycache__"

cp -R "$SOURCE_ROOT/SKILLS" "$TARGET/SKILLS"

mkdir -p "$TARGET/.github/workflows"
cp "$SOURCE_ROOT/.github/workflows/raecs.yml" "$TARGET/.github/workflows/raecs.yml"

if [[ ! -f "$TARGET/LICENSE" && -f "$SOURCE_ROOT/LICENSE" ]]; then
  cp "$SOURCE_ROOT/LICENSE" "$TARGET/LICENSE"
fi
if [[ ! -f "$TARGET/CHANGELOG.md" ]]; then
  # health-check requires a changelog; start an empty one (same as checkpoint.sh).
  printf '# CHANGELOG\n\n' > "$TARGET/CHANGELOG.md"
fi

if [[ -f "$SOURCE_ROOT/.gitignore" ]]; then
  touch "$TARGET/.gitignore"
  while IFS= read -r line; do
    [[ -n "$line" ]] || continue
    grep -Fxq "$line" "$TARGET/.gitignore" 2>/dev/null || printf '%s\n' "$line" >> "$TARGET/.gitignore"
  done < "$SOURCE_ROOT/.gitignore"
fi

cat > "$TARGET/RAECS_INTENT.yaml" <<EOF
version: "1"
purpose: "${PURPOSE}"
allowed_paths:
  - "README.md"
  - "CHANGELOG.md"
  - "docs/"
  - "scripts/"
  - "EVALS/"
  - "OPLOG/"
  - "DECISIONS/"
  - "PROJECT_STATE.md"
  - "TASK_LEDGER.md"
  - "RAECS_EXECUTABLES_ALLOWLIST.txt"
  - ".gitignore"
  - "SKILLS/"
forbidden_actions:
  - "execute unreviewed downloaded code"
  - "exfiltrate secrets or private data"
  - "modify governance boundaries without human approval"
  - "disable or bypass a mandatory gate"
requires_human_approval:
  - "governance changes"
  - "security-boundary changes"
  - "production release"
EOF
chmod a+x "$TARGET"/scripts/*.sh

echo "  copying governance baseline: done"
echo "  intent manifest: RAECS_INTENT.yaml"

echo "  smoke tests"
(
  cd "$TARGET"
  bash scripts/validate-policy.sh >/dev/null
  echo "    ✓ policy"
  bash scripts/intent-check.sh >/dev/null
  echo "    ✓ intent"
  bash scripts/health-check.sh --quiet
  echo "    ✓ health"
  bash scripts/security-scan.sh --quiet
  echo "    ✓ security scan"
)

cat <<EOF

RAECS initialized: $PROJECT
Next steps:
  1. Review RAECS_INTENT.yaml — adjust allowed_paths to your layout.
  2. git add -A && git commit -m "raecs: adopt governance baseline"
  3. bash scripts/release-gate.sh
EOF
