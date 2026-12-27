#!/usr/bin/env bash
# حماية main لمالك وحيد. تُشغَّل من جهازك بعد دفع الإصلاح.
gh api -X PUT repos/gophisb/raecs-v3/branches/main/protection --input - <<'JSON'
{
  "required_status_checks": {"strict": true, "contexts": ["guard", "governance"]},
  "enforce_admins": true,
  "required_pull_request_reviews": null,
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
JSON
