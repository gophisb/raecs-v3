# Upstream Skill Inventory and Integration Decisions

## Matt Pocock skills
Upstream: https://github.com/mattpocock/skills  
Pinned commit: `6634aff3416b6cd9cc6ac825ab68349096ff35eb`  
Inventory: 39 files named `SKILL.md` at the pinned commit.

### Integrated or adapted (22 upstream workflows represented in 22 RAECS engineering skills)

| Upstream skill | RAECS destination | Decision |
|---|---|---|
| code-review | engineering/code-review | Adapted |
| codebase-design | engineering/codebase-design | Adapted |
| diagnosing-bugs | engineering/diagnosing-bugs | Adapted |
| domain-modeling | engineering/domain-modeling | Adapted |
| grill-with-docs | engineering/requirements-discovery + specification | Merged and adapted |
| implement | engineering/implementation | Merged and adapted |
| implement-spec | engineering/implementation + task-decomposition | Merged; runtime-specific orchestration omitted |
| improve-codebase-architecture | engineering/architecture-assessment | Adapted; no unsolicited report/refactor |
| pr | engineering/pull-request-preparation | Adapted |
| prototype | engineering/prototyping | Adapted with isolation safeguards |
| research | engineering/research | Adapted |
| retro | engineering/retrospective | Adapted |
| tdd | engineering/tdd | Adapted |
| to-spec | engineering/specification | Adapted |
| to-tickets | engineering/task-decomposition | Adapted |
| triage | engineering/issue-triage | Adapted; tracker writes require approval |
| grilling + grill-me | engineering/requirements-discovery | Merged |
| writing-for-agents | engineering/agent-documentation | Adapted |
| handoff | engineering/handoff | Adapted |
| wayfinder | engineering/wayfinding | Adapted; tracker operations require approval |
| wizard | engineering/guided-setup | Adapted; secrets remain outside chat and logs |
| teach | engineering/engineering-teaching | Adapted to short, goal-linked engineering lessons |
| to-questionnaire | engineering/stakeholder-questionnaire | Adapted; external sending requires approval |

## Additional skills from other sources

| Source | RAECS destination | Decision |
|---|---|---|
| Human-provided `frontend-design` guidance | engineering/frontend-design | Adapted for RAECS; two-pass design review, product-specific visual identity, accessibility, explicit approval, bounded implementation, and evidence-based verification added |
| OpenClaw `control-ui-e2e` | engineering/browser-ui-e2e-testing | Adapted at pinned source commit `4df5c6a9d045d3263520ddfdd577ef6510407f66`; generalized browser proof, visual captures, recordings, interaction profiling, artifact retention, and run-inspector evidence. OpenClaw-specific paths, helper APIs, fixture names, and command examples were excluded. Three portable reference procedures were authored for visual proof, performance profiling, and execution evidence. |

## Deferred or excluded (15 Matt Pocock upstream files)

| Upstream skill(s) | Decision | Reason |
|---|---|---|
| ask-matt | Deferred | Upstream catalog router is replaced by the RAECS skill-routing map. |
| setup-matt-pocock-skills | Excluded | Installs/configures a specific upstream environment; not portable RAECS governance. |
| wait-what | Deferred | Conversation-repair style prompt, not a distinct engineering procedure. |
| claude-handoff, ea, loop-me, perfect-docs, setup-ts-deep-modules, software-factory, writing-beats, writing-fragments, writing-shape | Excluded for this pass | Marked in-progress upstream at the pinned revision; require separate maturity and dependency review. |
| git-guardrails-claude-code | Deferred | Claude Code-specific; RAECS already has Git integrity controls. |
| migrate-to-shoehorn | Excluded | Specific TypeScript testing utility migration, unrelated to RAECS core. |
| scaffold-exercises | Excluded | Bound to a specific course repository and linter, not portable engineering governance. |

## Integration boundary

These are curated adaptations, not wholesale copies. Upstream-specific subagent, worktree, issue-tracker, Claude Code, project filesystem, helper API, and command assumptions are not treated as available capabilities. Skills never grant permissions. RAECS policy, invariants, enforcement scripts, and human authority remain superior.
