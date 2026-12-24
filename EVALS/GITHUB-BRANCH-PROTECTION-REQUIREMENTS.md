# Required GitHub Controls for RAECS Governance

**Status:** REQUIRED BEFORE ANY CONSTITUTIONAL GOVERNANCE MERGE  
**Applies to:** main branch in gophisb/raecs-v3

The repository was inspected on 2026-12-24. GitHub reported main as unprotected and no repository rulesets were present. Repository-side scripts cannot prevent direct pushes when GitHub itself permits them.

## Required branch protection

Configure a branch ruleset targeting main with these controls:

- Require a pull request before merging.
- Require at least one approving human review.
- Dismiss stale approvals when new commits are pushed.
- Require approval of the most recent reviewable push where available.
- Require all conversations to be resolved.
- Require the status checks governance and constitution-tests.
- Require branches to be up to date before merging.
- Block force pushes and branch deletion.
- Do not allow bypass for administrators or repository roles, except a documented emergency process controlled by the human owner.

## Approval and ratification are separate

- A pull-request approval authorizes review of the exact proposed diff for merge.
- Constitutional ratification is a separate explicit decision and must update EVALS/CONSTITUTION-RATIFICATION.md with the approved version, effective date, and approval reference.
- A successful CI run is not a human approval or constitutional ratification.
- The enforcement approval record must remain pending until the exact enforcement diff has been reviewed.

## Verification after configuration

1. Read back the ruleset or branch protection settings from GitHub.
2. Confirm required checks are enforced, not merely displayed.
3. Attempt a test PR without approval and verify merge is blocked.
4. Attempt a protected governance change without approval evidence and verify the Git integrity gate fails.
5. Confirm main cannot be updated by direct push or force push.

Do not describe governance approval as technically enforced until these external GitHub controls are configured and independently verified.
