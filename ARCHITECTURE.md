# RAECS v3.0 Architecture

RAECS is a governance layer around engineering agents. It does not replace the application; it constrains how changes are proposed, executed, verified, recorded, and released.

```text
External law / platform / mandatory safety constraints
                         │
                         ▼
                  Human Authority
                         │
                         ▼
                 CONSTITUTION.md
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
   CONSTITUTION_SUPPLEMENT.md   INVARIANTS.md
              │                     │
              └──────────┬──────────┘
                         ▼
                 RAECS_POLICY.yaml
                         │
                         ▼
                      AGENTS.md
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
       Roles / Permissions      Skills (procedures)
              │                     │
              └──────────┬──────────┘
                         ▼
              Scripts / CI / Integrations
                         │
                         ▼
          Tests / Evidence / OPLOG / ADR / AAR
                         │
                         ▼
                Checkpoint / Release
```

## Separation of concerns
- The ratified Constitution defines the highest internal authority; until ratification, the existing approved baseline remains in force.
- The Supplement translates constitutional requirements into subordinate operational controls.
- Policy defines machine-readable boundaries consistent with the higher governance instruments.
- Agent rules define operating behavior within the approved hierarchy.
- Skills define procedures only and never grant authority.
- Invariants define non-negotiable properties.
- Scripts enforce repeatable gates.
- OPLOG records operations.
- ADR records significant decisions.
- AAR records failed or materially degraded work.
- Project state and changelog provide human-readable continuity.

## Design principles
1. Stability first.
2. Least privilege.
3. Small reversible changes.
4. Evidence over claims.
5. Human control over governance.
6. Offline/local artifacts remain deterministic where possible.
7. Stop-the-line on critical violations.
