# Upstream Skill Inventory and Integration Decisions

Upstream: https://github.com/mattpocock/skills  
Pinned commit: `6634aff3416b6cd9cc6ac825ab68349096ff35eb`  
Inventory: 39 files named `SKILL.md` at the pinned commit.

## Integrated or adapted (18 upstream workflows represented in 18 RAECS engineering skills)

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

## Deferred or excluded

| Upstream skill(s) | Decision | Reason |
|---|---|---|
| ask-matt | Deferred | Upstream catalog router replaced by the RAECS skill-routing map. |
| setup-matt-pocock-skills | Excluded | Installs/configures a specific upstream environment; not portable RAECS governance. |
| wayfinder | Deferred | Depends on an issue-tracker map and workflow not configured in this repository. |
| wizard | Deferred | Environment-specific interactive terminal workflow; inspect before any adoption. |
| teach | Deferred | Learning-workspace workflow, not a core engineering execution skill. |
| to-questionnaire | Deferred | Recipient-specific async discovery; can be added if a real RAECS workflow needs it. |
| wait-what | Deferred | Conversation repair/style instruction, not an engineering procedure. |
| claude-handoff, ea, loop-me, perfect-docs, setup-ts-deep-modules, software-factory, writing-beats, writing-fragments, writing-shape | Excluded for this pass | Marked in-progress upstream at the pinned revision; require separate maturity and dependency review. |
| git-guardrails-claude-code | Deferred | Claude Code-specific; RAECS already has Git integrity controls. |
| migrate-to-shoehorn | Excluded | Specific migration utility, unrelated to RAECS core. |
| scaffold-exercises | Deferred | Training/exercise workflow, not needed for governed project execution. |

## Integration boundary

This is a curated adaptation, not a wholesale copy. Upstream-specific subagent, worktree, issue-tracker, Claude Code, and local filesystem assumptions are not treated as available capabilities. Skills never grant permissions. RAECS policy, invariants, enforcement scripts, and human authority remain superior.
