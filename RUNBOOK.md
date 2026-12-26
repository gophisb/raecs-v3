# RAECS v3.1.0 Runbook

## First run
```bash
cd raecs-v3
bash scripts/validate-policy.sh
bash scripts/health-check.sh
bash scripts/verify-invariants.sh --report
```

## Before a commit
```bash
bash scripts/verify-invariants.sh --report
bash scripts/health-check.sh
```

## After a completed task
```bash
bash scripts/checkpoint.sh "TASK-ID" "Short description"
```

## After failure
```bash
bash scripts/aar.sh "TASK-ID" "HIGH"
```

Then document the root cause, resolution, prevention, and action items.

## Governance change
1. Stop normal execution.
2. Create an ADR.
3. Obtain human approval.
4. Update version.
5. Run release verification.
6. Record the change in CHANGELOG.

## Recovery
Never bypass a failing invariant to obtain a green build. Restore the last known-good state, investigate, then re-run the complete gate.

## Branch protection (recommended)

A gate nobody is forced to pass is only advisory. On GitHub open
Settings → Branches → add a rule for `main`:

1. **Require a pull request before merging** (at least 1 approval).
2. **Require status checks to pass**: the `governance` job of
   "RAECS Governance Gate".
3. **Require branches to be up to date** before merging.
4. **Disallow force pushes and deletions**.
5. Optionally **require signed commits** — the RAECS history is PGP-signed.

The same via GitHub CLI:

```bash
gh api -X PATCH repos/OWNER/REPO/branches/main/protection \
  -f 'required_status_checks[strict]=true' \
  -f 'required_status_checks[contexts][]=governance' \
  -f 'enforce_admins=true' \
  -f 'required_pull_request_reviews[required_approving_review_count]=1' \
  -f 'restrictions=null' \
  -f 'allow_force_pushes=false' \
  -f 'allow_deletions=false'
```

Every run — including failed gates — uploads a `raecs-evidence-*` artifact
containing the status report, objective evidence, verification log, and the
evidence chain, so red builds keep their evidence too.

## Evidence chain bootstrap and anchoring

The release gate **verifies** the evidence chain; it never records one. Before
the first release-gate run in a repository, an operator explicitly initializes
or refreshes the chain (`make evidence`) and commits the resulting
`EVALS/EVIDENCE_CHAIN.sha256`. Verification is fail-closed: a missing, empty,
malformed, stale, or internally inconsistent chain fails the gate. For an
external anchor, set the repository variable `RAECS_EVIDENCE_CHAIN_HEAD` to the
expected chain-head hash (the first field of the last chain entry); the gate
then also fails on any head mismatch. Branch protection and CODEOWNERS review
remain operator-configured GitHub settings and must be enabled separately —
see the branch-protection guidance above.
