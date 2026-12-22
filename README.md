# RAECS v3.1.0

**Rafeeq Autonomous Engineering Command System**

RAECS is an engineering-governance baseline for AI agents. Its purpose is not to make agents autonomous without limits; it is to make autonomy **bounded, auditable, reversible, and subordinate to explicit human authority**.

## Core chain

**Policy → Agent Rules → Invariants → Execution → Verification → Logging → Learning Review → Decision Review → Checkpoint/Release**

## Quick start

```bash
bash scripts/validate-policy.sh
bash scripts/health-check.sh
bash scripts/security-scan.sh --report
bash scripts/intent-check.sh
bash scripts/permissions-check.sh
bash scripts/status-report.sh
bash scripts/dependency-audit.sh
bash scripts/consensus-gate.sh
bash scripts/evidence-chain.sh verify
bash scripts/verify-invariants.sh --report
```

For an application repository, run the same gates from the repository root after integrating the `scripts/` and governance files.

## Repository map

- `AGENTS.md` — agent operating rules.
- `INVARIANTS.md` — non-negotiable system properties, including learning boundaries.
- `RAECS_POLICY.yaml` — machine-readable policy and propose-only learning controls.
- `ARCHITECTURE.md` — system model and governed learning flow.
- `PROJECT_STATE.md` — continuity and current posture.
- `TASK_LEDGER.md` — bounded work tracking and learning implementation backlog.
- `DECISIONS/` — ADR/AAR records and templates.
- `OPLOG/` — operational audit trail and source evidence.
- `EVALS/` — release evidence and the `CONTINUOUS-IMPROVEMENT.md` learning specification.
- `scripts/` — repeatable enforcement gates.

## Continuous learning boundary

RAECS V3.1 defines two periodic, out-of-request review loops: query-knowledge curation and recurring-failure analysis. Both produce non-authoritative candidates. A candidate must be actionable, generalizable, non-obvious, evidence-backed, privacy-reviewed, and explicitly approved by a human before activation. Improvement proposals use separate branches and pull requests; self-approval and auto-merge are prohibited.

The current change establishes the governance specification only. Runtime collectors, schedulers, semantic indexes, and automated PR drafting are not yet implemented. See [the continuous-improvement specification](EVALS/CONTINUOUS-IMPROVEMENT.md) and [its ADR](DECISIONS/ADR-20261222-001-continuous-learning.md).

- `scripts/security-scan.sh` — scans for hidden files, unapproved executables, hooks, persistence artifacts, and high-risk commands.
- `RAECS_INTENT.yaml` — records approved purpose, paths, forbidden actions, and human-approval boundaries.
- `RAECS_EXECUTABLES_ALLOWLIST.txt` — explicit allowlist for executable files.
- `scripts/dependency-audit.sh` — audits supported application dependencies when manifests exist.
- `scripts/static-analysis.sh` — runs ShellCheck, Bandit, or Semgrep when applicable and available.
- `scripts/git-integrity.sh` — checks hooks, protected governance changes, and diff integrity.
- `scripts/consensus-gate.sh` — requires independent security, Git, and static-analysis controls to agree.
- `scripts/evidence-chain.sh` — maintains a tamper-evident local hash chain for evidence records.
- `scripts/sandbox-exec.sh` — fail-closed Linux namespace wrapper with network disabled by default.
- `scripts/artifact-sign.sh` — creates SHA-256 manifests and optionally GPG-signs artifacts.
- `RAECS_ROLES.yaml` and `scripts/permissions-check.sh` — centralized roles and separation-of-duties rules.
- `scripts/status-report.sh` — prints a local operational status report.
- `scripts/evidence-export.sh` — creates a portable, hashed evidence bundle without application secrets by default.

The advanced controls are deliberately honest about their boundary. Intent manifests validate declared scope but cannot read an agent's mind; local evidence chains detect later tampering but are not a distributed notarization service; consensus combines independent local gates but is not three independent security experts; and static analysis cannot prove the absence of every zero-day. Production or military use additionally requires isolated execution, signed artifacts, protected branches, external key management, network controls, incident response, redundancy, and formal certification.

## Safety model

Governance changes, permission expansion, destructive actions, security-boundary changes, learning-memory activation, and production releases require human approval. A failed mandatory gate blocks checkpoint/release.

## License
Add the project's chosen open-source license before public distribution.
