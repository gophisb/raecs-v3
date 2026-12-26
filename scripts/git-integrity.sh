#!/usr/bin/env bash
# RAECS Git integrity gate.
set -euo pipefail
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
findings=0
fail(){ findings=$((findings+1)); printf '  ✗ GIT [%s] %s\n' "$1" "$2"; }

if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  printf '  ✓ Git work tree detected\n'
else
  fail "REPOSITORY" "not inside a Git work tree"
fi

if git ls-files -z | grep -zEq '(^|/)\.git/hooks/'; then
  fail "HOOK" "tracked Git hook detected"
else
  printf '  ✓ no tracked Git hooks\n'
fi

protected='^(AGENTS\.md|INVARIANTS\.md|RAECS_POLICY\.yaml|RAECS_INTENT\.yaml|EVALS/GOVERNANCE-APPROVAL\.md|EVALS/GOVERNANCE-APPROVAL\.md\.sig|EVALS/governance-allowed-signers|\.gitignore|Makefile|\.github/workflows/.*|\.github/CODEOWNERS|scripts/release-gate\.sh|scripts/evidence-chain\.sh|scripts/consensus-gate\.sh|scripts/git-integrity\.sh|scripts/scope_check\.py|scripts/verify-invariants\.sh|scripts/security-scan\.sh|scripts/validate-policy\.sh|scripts/intent-check\.sh|scripts/permissions-check\.sh|scripts/secrets-audit\.sh|scripts/static-analysis\.sh|scripts/objective-evidence\.sh|scripts/verify-objective-evidence\.sh|scripts/tests/.*)$'
mapfile -t changed < <({ git diff --name-only; git diff --cached --name-only; git diff --name-only HEAD^ HEAD 2>/dev/null || true; } | sort -u)
protected_changes=()
for path in "${changed[@]}"; do
  [[ "$path" =~ $protected ]] && protected_changes+=("$path")
done
approval_file='EVALS/GOVERNANCE-APPROVAL.md'
approval_sig="${approval_file}.sig"
allowed_signers='EVALS/governance-allowed-signers'
approval_verified=0
if [[ -f "$approval_file" && -f "$approval_sig" && -f "$allowed_signers" ]] \
  && grep -q '^status: approved$' "$approval_file" 2>/dev/null; then
  pin_ok=1
  expected_signers_sha="${RAECS_GOVERNANCE_ALLOWED_SIGNERS_SHA256:-}"
  if [[ -n "$expected_signers_sha" ]]; then
    actual_signers_sha=$(sha256sum "$allowed_signers" | awk '{print $1}')
    [[ "$actual_signers_sha" == "$expected_signers_sha" ]] || pin_ok=0
  fi
  if ((pin_ok)) && command -v ssh-keygen >/dev/null 2>&1 \
    && ssh-keygen -Y verify -f "$allowed_signers" -I governance@raecs.local \
      -n raecs-governance -s "$approval_sig" < "$approval_file" >/dev/null 2>&1; then
    approval_verified=1
  fi
fi
if ((${#protected_changes[@]})); then
  if ((approval_verified)); then
    printf '  ✓ protected changes covered by verified signed governance approval\n'
  else
    fail "PROTECTED_CHANGE" "governance files changed without a valid signed governance approval: ${protected_changes[*]}"
  fi
else
  printf '  ✓ no protected governance changes detected\n'
fi

if git diff --check; then
  printf '  ✓ whitespace and conflict-marker check passed\n'
else
  fail "DIFF_CHECK" "Git reported whitespace errors"
fi

if ((findings)); then exit 1; fi
printf '  ✓ Git integrity passed\n'
