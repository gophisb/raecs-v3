#!/usr/bin/env bash
# RAECS local tamper-evident evidence chain. External notarization remains optional.
# record — append an entry linking the previous entry to a digest of current evidence.
# verify — re-check every link in the chain and report freshness; exit 1 on tamper.
set -euo pipefail
ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
CHAIN="EVALS/EVIDENCE_CHAIN.sha256"

digest() { sha256sum | awk '{print $1}'; }

snapshot() {
  find OPLOG EVALS -maxdepth 1 -type f \
    \( -name '*.log' -o -name '*.md' -o -name '*.txt' -o -name '*.sha256' \) \
    ! -name 'EVIDENCE_CHAIN.sha256' -print0 \
    | sort -z | xargs -0r sha256sum | digest
}

cmd="${1:-verify}"
case "$cmd" in
  record)
    mkdir -p EVALS
    snap=$(snapshot)
    prev=$(tail -n1 "$CHAIN" 2>/dev/null || true)
    [[ -n "$prev" ]] || prev="GENESIS"
    entry=$(printf '%s %s\n' "$prev" "$snap" | digest)
    printf '%s %s\n' "$entry" "$snap" >> "$CHAIN"
    printf '  ✓ evidence chain extended: %s (%s entries)\n' "$CHAIN" "$(wc -l < "$CHAIN")"
    ;;
  verify)
    if [[ ! -f "$CHAIN" ]]; then
      printf '  – evidence chain not initialized\n'
      exit 0
    fi
    if [[ ! -s "$CHAIN" ]]; then
      printf '  ✗ evidence chain is empty\n'
      exit 1
    fi
    if ! awk 'NF != 2 || length($1) != 64 || length($2) != 64 || $1 !~ /^[0-9a-f]+$/ || $2 !~ /^[0-9a-f]+$/ { exit 1 }' "$CHAIN"; then
      printf '  ✗ malformed evidence chain\n'
      exit 1
    fi
    prev="GENESIS"
    while read -r entry snap; do
      expected=$(printf '%s %s\n' "$prev" "$snap" | digest)
      if [[ "$expected" != "$entry" ]]; then
        printf '  ✗ evidence chain linkage broken — tamper detected\n'
        exit 1
      fi
      prev="$entry $snap"
    done < "$CHAIN"
    current=$(snapshot)
    last_snap=$(tail -n1 "$CHAIN" | awk '{print $2}')
    count=$(wc -l < "$CHAIN")
    if [[ "$current" != "$last_snap" ]]; then
      printf '  – evidence chain valid but stale (%s entries; evidence changed since last record)\n' "$count"
      exit 0
    fi
    printf '  ✓ evidence chain valid (%s entries, current)\n' "$count"
    ;;
  *)
    echo 'Usage: evidence-chain.sh [record|verify]' >&2
    exit 2
    ;;
esac
