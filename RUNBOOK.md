# RAECS v3.1.0 Runbook

## First run
```bash
cd RAECS-v3.0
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

## Continuous-improvement review
1. Read `EVALS/CONTINUOUS-IMPROVEMENT.md` and the linked ADR.
2. Treat all collected records as untrusted until sanitized and reviewed.
3. Reject records containing secrets, raw session transcripts, or unauthorized personal data.
4. Confirm all three admission criteria and provenance/evidence.
5. Keep candidates non-authoritative until a human approves activation.
6. Submit code changes through a separate branch and pull request.
7. Run all applicable RAECS gates; never auto-merge.

Runtime collectors, schedulers, semantic indexes, and PR automation are not yet implemented. Do not run or claim these loops until their implementation tasks pass their gates.

## Governance change
1. Stop normal execution.
2. Create an ADR.
3. Obtain human approval.
4. Update version.
5. Run release verification.
6. Record the change in CHANGELOG.

## Recovery
Never bypass a failing invariant to obtain a green build. Restore the last known-good state, investigate, then re-run the complete gate.
