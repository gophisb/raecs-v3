#!/usr/bin/env bash
# RAECS adoption initializer: govern an existing Git repository with RAECS v3.1.0.
# Existing target files are preserved by default; --force is the explicit overwrite path.
set -euo pipefail

SOURCE_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

usage() {
  cat >&2 <<'EOF'
Usage: scripts/init.sh [options] TARGET_DIR

Adopt the RAECS v3.1.0 governance baseline in an existing Git repository.

Options:
  --project NAME    Project name for the intent manifest (default: TARGET basename)
  --purpose TEXT    Purpose for the intent manifest (default: generated)
  --force           Explicitly overwrite/re-initialize RAECS-managed files
  -h, --help        Show this help

The target must already be a Git repository (run git init first).
Existing project files are preserved by default, including AGENTS.md,
governance files, scripts, skills, and workflow files. Use --force only
after reviewing the files that will be replaced.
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
if ! git -C "$TARGET" rev-parse --show-toplevel >/dev/null 2>&1 ||
   [[ "$(git -C "$TARGET" rev-parse --show-toplevel 2>/dev/null)" != "$TARGET" ]]; then
  echo "Target is not the root of a Git working tree: $TARGET" >&2
  echo "Run 'git init' there first, then re-run scripts/init.sh." >&2
  exit 1
fi
[[ -n "$PROJECT" ]] || PROJECT="$(basename -- "$TARGET")"
[[ -n "$PURPOSE" ]] || PURPOSE="Govern engineering work in ${PROJECT} under RAECS v3.1.0"

if [[ -f "$TARGET/RAECS_POLICY.yaml" && "$FORCE" -ne 1 ]]; then
  echo "Target is already governed by RAECS (RAECS_POLICY.yaml exists)." >&2
  echo "Use --force to re-initialize, or edit the existing governance files." >&2
  exit 1
fi
if [[ -e "$TARGET/RAECS_INTENT.yaml" && "$FORCE" -ne 1 ]]; then
  echo "Target already contains RAECS_INTENT.yaml; refusing to replace it." >&2
  echo "Review it and use --force only if replacement is intentional." >&2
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
  if [[ -e "$TARGET/$file" && "$FORCE" -ne 1 ]]; then
    echo "  preserving existing: $file"
  else
    cp "$SOURCE_ROOT/$file" "$TARGET/$file"
  fi
done

for dir in DECISIONS EVALS OPLOG scripts SKILLS; do
  mkdir -p "$TARGET/$dir"
done

if [[ "$FORCE" -eq 1 ]]; then
  cp "$SOURCE_ROOT"/DECISIONS/*-TEMPLATE.md "$TARGET/DECISIONS/"
else
  cp -n "$SOURCE_ROOT"/DECISIONS/*-TEMPLATE.md "$TARGET/DECISIONS/"
fi

for source_file in "$SOURCE_ROOT"/EVALS/*.md; do
  name="${source_file##*/}"
  destination="$TARGET/EVALS/$name"
  if [[ ! -e "$destination" || "$FORCE" -eq 1 ]]; then
    cp "$source_file" "$destination"
    if [[ "$name" == "GOVERNANCE-APPROVAL.md" ]]; then
      # A newly adopted baseline starts unapproved; an existing record is preserved.
      sed -i 's/^status: approved$/status: pending/' "$destination"
    fi
  else
    echo "  preserving existing: EVALS/$name"
  fi
done

if [[ -f "$SOURCE_ROOT/OPLOG/.gitkeep" ]]; then
  if [[ "$FORCE" -eq 1 ]]; then
    cp "$SOURCE_ROOT/OPLOG/.gitkeep" "$TARGET/OPLOG/.gitkeep"
  else
    cp -n "$SOURCE_ROOT/OPLOG/.gitkeep" "$TARGET/OPLOG/.gitkeep"
  fi
fi

if [[ "$FORCE" -eq 1 ]]; then
  cp -R "$SOURCE_ROOT/scripts/." "$TARGET/scripts/"
  cp -R "$SOURCE_ROOT/SKILLS/." "$TARGET/SKILLS/"
else
  cp -Rn "$SOURCE_ROOT/scripts/." "$TARGET/scripts/"
  cp -Rn "$SOURCE_ROOT/SKILLS/." "$TARGET/SKILLS/"
fi

mkdir -p "$TARGET/.github/workflows"
if [[ ! -e "$TARGET/.github/workflows/raecs.yml" || "$FORCE" -eq 1 ]]; then
  cp "$SOURCE_ROOT/.github/workflows/raecs.yml" "$TARGET/.github/workflows/raecs.yml"
else
  echo "  preserving existing: .github/workflows/raecs.yml"
fi

if [[ ! -f "$TARGET/LICENSE" && -f "$SOURCE_ROOT/LICENSE" ]]; then
  cp "$SOURCE_ROOT/LICENSE" "$TARGET/LICENSE"
fi
if [[ ! -f "$TARGET/CHANGELOG.md" ]]; then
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
