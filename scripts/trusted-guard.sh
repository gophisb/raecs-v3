#!/usr/bin/env bash
# حارس موثوق: يُشغَّل من الفرع الأساسي ويقرأ الفرع المقترح كبيانات فقط.
# الاستخدام: trusted-guard.sh BASE HEAD [--print]
set -euo pipefail
export LC_ALL=C
base=$(git merge-base "$1" "$2")
head=$(git rev-parse --verify "$2^{commit}")
record='EVALS/GOVERNANCE-APPROVAL.md'
protected='^(AGENTS\.md|INVARIANTS\.md|RAECS_[A-Z_]+\.(yaml|txt)|Makefile|\.gitignore|\.github/.*|scripts/.*|EVALS/GOVERNANCE-APPROVAL\.md(\.sig)?|EVALS/governance-allowed-signers)$'
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT

git diff -z --name-only --no-renames "$base" "$head" > "$tmp/changed"
found=()
while IFS= read -r -d '' p; do
  if [[ "$p" =~ $protected ]]; then found+=("$p"); fi
done < "$tmp/changed"
if ((${#found[@]} == 0)); then echo "PASS: no protected changes"; exit 0; fi

# بصمة التغييرات المحمية (دون ملفي الموافقة نفسيهما)
digest=$(for p in "${found[@]}"; do
  [[ "$p" == "$record" || "$p" == "$record.sig" ]] && continue
  printf '%q %s\n' "$p" "$(git ls-tree "$head" -- "$p" | awk '{print $1, $3}')"
done | sha256sum | awk '{print $1}')

if [[ "${3:-}" == "--print" ]]; then
  printf 'base_sha: %s\nchanges_sha256: %s\n' "$base" "$digest"; exit 0
fi

fail(){ echo "FAIL: $1"; printf '  %q\n' "${found[@]}"; exit 1; }
git show "$base:EVALS/governance-allowed-signers" > "$tmp/signers" 2>/dev/null || fail "no trusted signer on base"
git show "$head:$record" > "$tmp/record" 2>/dev/null || fail "approval record missing"
git show "$head:$record.sig" > "$tmp/sig" 2>/dev/null || fail "signature missing"
grep -qx 'status: approved' "$tmp/record" || fail "not approved"
grep -qx "base_sha: $base" "$tmp/record" || fail "approval is for another base"
grep -qx "changes_sha256: $digest" "$tmp/record" || fail "approval does not match these changes"
ssh-keygen -Y verify -f "$tmp/signers" -I governance@raecs.local -n raecs-governance \
  -s "$tmp/sig" < "$tmp/record" >/dev/null 2>&1 || fail "bad signature"
echo "PASS: protected changes match signed approval"
