# Integration Notes

## Current status

RAECS v3.1.0 is the current released baseline. Changes made on
`fix/fail-closed-init-protection` are review work only until the branch's
tests and CI checks pass and a human approves any merge.

## Adoption safety

- `scripts/init.sh` preserves existing target files by default, including
  `AGENTS.md`, existing governance records, scripts, skills, and the
  `.github/workflows/raecs.yml` workflow.
- An existing `RAECS_INTENT.yaml` without an existing RAECS policy causes
  adoption to stop rather than overwrite the project's file.
- `--force` is an explicit overwrite path. Review the target diff and back
  up the project before using it.
- RAECS must be tested on a disposable project before adoption into SANAD.
  Do not run the initializer against SANAD as a first integration test.

## Verification limits

- `scripts/security-scan.sh` uses `grep -I` to scan text and ignore binary
  files; it no longer depends on the optional `file` utility.
- `scripts/static-analysis.sh` always runs shell syntax checks, but reports
  when ShellCheck, Bandit, or Semgrep are unavailable locally. A local PASS
  with those tools absent is not evidence that those analyses ran.
- CI must install and execute the configured analysis tools successfully
  before treating the full static-analysis layer as verified.

## Integration boundary

RAECS governs the development workflow: intent, scope, approvals, tests,
evidence, and release checks. The host project retains its own runtime
authorization and security gates. In SANAD, RAECS must not replace or bypass
SANAD's runtime policy/security gate or owner-approval requirements.
