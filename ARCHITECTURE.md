# RAECS v3.1.0 Architecture

RAECS is a governance layer around engineering agents. It constrains how work is proposed, executed, verified, recorded, learned from, and released. It does not replace the governed application or its runtime.

```text
Human Authority
      │
      ▼
RAECS_POLICY.yaml ──► AGENTS.md
      │                   │
      ▼                   ▼
INVARIANTS.md ─────► Agent Task Scope
      │                   │
      └───────┬───────────┘
              ▼
        Engineering Work
              │
      ┌───────┴────────┐
      ▼                ▼
Health / Tests    Invariant Gate
      │                │
      └───────┬────────┘
              ▼
      OPLOG + PROJECT_STATE
              │
       ┌──────┴───────────────┐
       ▼                      ▼
      ADR / AAR        Sanitized Evidence
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
             Query Curation      Failure-Pattern Review
                    │                   │
                    └─────────┬─────────┘
                              ▼
                    Non-authoritative Candidates
                              │
                    Criteria + Privacy + Evidence
                              │
                              ▼
                      Human Review / Approval
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
             Approved Knowledge   Improvement PR
                    │                   │
                    ▼                   ▼
              Versioned /        RAECS Gates + Human
              Reversible         Review; No Auto-Merge
                    └─────────┬─────────┘
                              ▼
                       Checkpoint / Release
```

## Separation of concerns
- Policy defines machine-readable boundaries.
- Agent rules define operating behavior.
- Invariants define non-negotiable system properties.
- Scripts enforce repeatable gates.
- OPLOG records operations and supplies auditable evidence.
- ADR records significant decisions; AAR records failed or materially degraded work.
- The learning capability curates only sanitized, evidence-backed candidates; it does not replace OPLOG/AAR or become a source of policy truth.
- Human review controls activation and improvement PR acceptance.
- Project state and changelog provide human-readable continuity.

## Continuous learning boundaries
- Query curation and failure-pattern review are periodic, out-of-request loops.
- Candidate knowledge is non-authoritative until human approval.
- Semantic indexes are optional, derived, and rebuildable.
- Raw transcripts, secrets, credentials, and unauthorized personal data are excluded.
- No automatic activation, self-approval, auto-merge, or autonomous governance mutation is permitted.
- Runtime adapters, schedulers, and semantic storage are not included in the current repository implementation.

## Design principles
1. Stability first.
2. Least privilege.
3. Small reversible changes.
4. Evidence over claims.
5. Human control over governance and learning activation.
6. Offline/local artifacts remain deterministic where possible.
7. Stop-the-line on critical violations.
