# RAECS v3.0

**Rafeeq Autonomous Engineering Command System**

RAECS is an engineering-governance baseline for AI agents. Its purpose is not to make agents autonomous without limits; it is to make autonomy **bounded, auditable, reversible, and subordinate to explicit human authority**.

## Core chain

**Human Authority → Constitution (after ratification) → Supplement + Invariants → Machine Policy → Agent Rules → Roles + Skills → Enforcement → Verification → Audit → Release**

## Skills

The RAECS constitution and policy govern all skills. Skills provide repeatable engineering procedures; they do not grant permissions or override human approval requirements.

- [Engineering skills index (22 skills)](SKILLS/engineering/README.md)
- [Upstream inventory and integration decisions](SKILLS/SOURCE-AUDIT.md)
- [Original constitution skill](SKILLS/constitution/SKILL.md)
- [Third-party notices and attribution](SKILLS/THIRD-PARTY-NOTICES.md)

## Quick start

Run only scripts present in this repository and applicable to the project. Examples of current files include:

```bash
bash scripts/validate-policy.sh
bash scripts/health-check.sh
bash scripts/security-scan.sh --report
bash scripts/intent-check.sh
bash scripts/permissions-check.sh
bash scripts/status-report.sh
bash scripts/dependency-audit.sh
bash scripts/verify-invariants.sh --report
```

Do not assume a named gate exists unless its script is present. Verify the current `scripts/` directory before invoking a gate.

For an application repository, run the applicable gates from the repository root after integrating the governance files and scripts.

## Repository map

- `CONSTITUTION.md` — proposed highest internal governance instrument; not effective until ratified.
- `CONSTITUTION_SUPPLEMENT.md` — proposed subordinate operational controls.
- `AGENTS.md` — agent operating rules.
- `INVARIANTS.md` — non-negotiable system properties.
- `RAECS_POLICY.yaml` — machine-readable policy.
- `ARCHITECTURE.md` — system model.
- `PROJECT_STATE.md` — continuity and current posture.
- `TASK_LEDGER.md` — bounded work tracking.
- `SKILLS/` — governed engineering procedures, source audit, and third-party notices.
- `DECISIONS/` — ADR/AAR records and templates.
- `OPLOG/` — operational audit trail.
- `EVALS/` — release evidence.
- `scripts/` — repeatable enforcement gates.
- `scripts/security-scan.sh` — scans for hidden files, unapproved executables, hooks, persistence artifacts, and high-risk commands.
- `RAECS_INTENT.yaml` — records approved purpose, paths, forbidden actions, and human-approval boundaries.
- `RAECS_EXECUTABLES_ALLOWLIST.txt` — explicit allowlist for executable files.
- `scripts/dependency-audit.sh` — audits supported application dependencies when manifests exist.
- `scripts/static-analysis.sh` — runs ShellCheck, Bandit, or Semgrep when applicable and available.
- `scripts/git-integrity.sh` — checks hooks, protected governance changes, and diff integrity.
- `scripts/constitution_check.py` — checks constitutional status, hierarchy, ratification evidence, and policy protection.
- `scripts/sandbox-exec.sh` — fail-closed Linux namespace wrapper with network disabled by default.
- `scripts/artifact-sign.sh` — creates SHA-256 manifests and optionally GPG-signs artifacts.
- `RAECS_ROLES.yaml` and `scripts/permissions-check.sh` — centralized roles and separation-of-duties rules.
- `scripts/status-report.sh` — prints a local operational status report.
- `scripts/evidence-export.sh` — creates a portable, hashed evidence bundle without application secrets by default.

## Safety model

Governance changes, permission expansion, destructive actions, security-boundary changes, and production releases require human approval. A failed mandatory gate blocks checkpoint/release. Skills are advisory procedures; scripts and CI are the enforcement mechanisms.

## License
Add the project's chosen open-source license before public distribution.
