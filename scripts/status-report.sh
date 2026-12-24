#!/usr/bin/env bash
# RAECS local operational status report.
set -euo pipefail
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
printf '%s\n' 'RAECS OPERATIONAL STATUS' '========================'
printf 'version: '; sed -n 's/^version: //p' RAECS_POLICY.yaml | head -n1
printf 'branch: '; git branch --show-current
printf 'commit: '; git rev-parse --short HEAD
printf 'worktree: '; [[ -z "$(git status --porcelain)" ]] && echo clean || echo changes-present
fail=0
printf 'intent: '
if bash scripts/intent-check.sh >/dev/null 2>&1; then echo valid; else echo INVALID; fail=1; fi
printf 'roles: '
if bash scripts/permissions-check.sh >/dev/null 2>&1; then echo valid; else echo INVALID; fail=1; fi
printf 'evidence: '
if [[ -f scripts/evidence-chain.sh ]]; then
  if ev=$(bash scripts/evidence-chain.sh verify 2>&1); then
    printf '%s\n' "$ev" | tail -n1 | sed 's/^[[:space:]]*//'
  else
    echo INVALID
    fail=1
  fi
else
  echo not-initialized
fi
printf 'last-oplog: '; find OPLOG -maxdepth 1 -type f -name '*.log' -printf '%T@ %p\n' | sort -nr | head -n1 | cut -d' ' -f2- || echo none
if (( fail )); then
  echo 'RAECS status: DEGRADED — one or more checks are invalid'
  exit 1
fi
