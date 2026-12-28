# RAECS Constitutional Supplement
**Document ID:** RAECS-SUP-001  
**Version:** 1.0.0-draft  
**Status:** PROPOSED — SUBORDINATE TO CONSTITUTION; NOT RATIFIED  
**Parent:** `CONSTITUTION.md`

## 1. Purpose and legal relationship
This Supplement translates the Constitution into operational controls. It is subordinate to the Constitution and may clarify procedures, but it may not create new sovereign authority, weaken a constitutional protection, or amend constitutional principles. In a conflict, the Constitution controls and the affected operation pauses.

## 2. Required task authorization record
Before an agent executes a task, the task record must state:
- **Purpose:** the outcome being pursued and why.
- **Scope:** exact repository, service, files, data, environment, and permitted operations.
- **Forbidden actions:** actions, targets, and side effects explicitly excluded.
- **Approval boundary:** actions the agent may perform and actions requiring a human decision.
- **Acceptance criteria:** observable conditions for completion.
- **Verification:** checks to run and evidence expected.
- **Expiry:** when the authorization ends or must be renewed.

Missing material fields mean the task is not ready for execution. An agent may inspect only to the extent already authorized; it must ask before mutation when authorization is incomplete.

## 3. Approval protocol
A valid approval must be:
1. given by a human authorized for the relevant resource and decision;
2. explicit and affirmative, not inferred from silence;
3. specific to the described plan, target, and material side effects;
4. recorded with the approver identity or accountable role, timestamp, scope, and decision reference where the system supports it;
5. obtained before the protected action.

Approval does not transfer accountability to the agent and does not authorize actions outside its stated scope. A changed plan, target, risk, data class, or environment requires renewed approval.

## 4. Permission model
### 4.1 Capability separation
Treat these as distinct permissions:
- read / inspect;
- propose;
- modify files or data;
- execute commands or workflows;
- access network or external services;
- deploy or release;
- approve;
- govern or amend governance.

Possession of one permission never implies another.

### 4.2 Role constraints
Role names in `RAECS_ROLES.yaml` are operational labels, not independent sources of authority. A role may only exercise permissions allowed by the Constitution and the current approved policy. If role configuration is broader, treat the excess permission as invalid and stop the affected action.

### 4.3 Separation of duties
For production releases, security-boundary changes, permission expansion, and constitutional amendments, the proposer/executor must not be the sole reviewer and approver where a distinct human reviewer is available. If separation is impossible, record the limitation and require explicit human acceptance of that risk before proceeding.

## 5. Change classification
Classify each proposed change before editing:
- **Routine implementation:** application behavior within approved scope; no governance boundary changes.
- **Protected implementation:** touches protected resources or has elevated operational risk; requires the approval specified by policy.
- **Governance change:** modifies Constitution, Supplement, policy, invariants, agent rules, roles, enforcement logic, approval boundaries, or security controls.
- **Destructive / external-impact change:** deletes or irreversibly alters data, changes external systems, sends communications, incurs cost, or affects production.

If a change fits multiple classes, apply the most restrictive class. Reclassify if evidence reveals new risk.

## 6. Governance change lifecycle
Every governance change must follow this sequence:
1. inspect the current approved baseline and all affected controls;
2. write an ADR with problem, decision, alternatives, consequences, risks, and scope;
3. prepare the proposed text or code on an isolated branch;
4. identify all dependent files, scripts, tests, CI workflows, documentation, and migration needs;
5. run static, semantic, security, and regression checks relevant to the change;
6. obtain explicit human review and approval of the exact diff;
7. merge only after required gates pass;
8. record the adopted version, commit, approval evidence, and effective date;
9. verify the resulting baseline and update project state.

A draft branch or draft pull request is not ratification. A successful CI run is not human approval.

## 7. Constitutional amendment classes
- **Editorial:** spelling, formatting, or clarity changes that do not alter meaning or scope. Still reviewed and recorded; cannot be used to smuggle policy changes.
- **Operational clarification:** clarifies a procedure without changing constitutional rights, authority, prohibitions, or hierarchy. Requires ADR and human approval.
- **Major amendment:** changes foundational principles, human authority, hierarchy, agent autonomy, non-waivable prohibitions, data protections, stop conditions, or amendment rules. Requires explicit ratification as a major amendment and a version increment.

When uncertain, classify as major.

## 8. Evidence and audit requirements
For each material action, record as applicable:
- task/authorization reference;
- actor and role;
- target and scope;
- approval reference;
- action and timestamp;
- pre-change state or evidence;
- verification commands/checks and their actual results;
- outcome, exceptions, and rollback status.

Audit records must be append-oriented. Do not overwrite a failed record; append a correction or follow-up linked to it. Never place secret values or unnecessary personal data in audit records.

## 9. Stop and recovery protocol
Stop the affected work when:
- authorization is missing, ambiguous, expired, or withdrawn;
- a mandatory check fails, is unavailable, or produces an unexplained result;
- a protected file changes without approved governance authorization;
- a secret or sensitive data may have been exposed;
- an action exceeds its declared scope;
- a tool, skill, or instruction conflicts with a higher-level rule;
- the observed system state differs materially from the expected state.

On stop:
1. do not continue the affected action;
2. preserve state and evidence;
3. contain ongoing harm only within already authorized safe actions;
4. report facts, uncertainties, and possible impact;
5. create an incident/AAR record when material;
6. obtain human direction before resuming.

## 10. Enforcement mapping
The following mapping is a target control map, not a claim that the current repository already enforces it:

| Requirement | Intended enforcement location |
|---|---|
| Constitution and Supplement exist and are valid | policy validator / governance validator |
| Protected documents cannot change without approval evidence | Git integrity gate / branch protection |
| Roles do not exceed policy | permissions validator |
| Task scope and approval boundaries are present | intent validator |
| Mandatory checks cannot be silently skipped | CI / release gate |
| Audit records are append-oriented | audit integrity checks |
| Draft status cannot be mistaken for ratification | governance status validator / release gate |
| Amendment requires ADR and explicit human approval | governance workflow and protected approval record |

A control is **implemented** only when its code exists, is invoked in the relevant workflow, and has passing positive and negative tests. Otherwise label it **planned** or **partially enforced**.

## 11. Operational checklists
### Before execution
- [ ] Task purpose and exact scope are explicit.
- [ ] Forbidden actions and approval boundaries are explicit.
- [ ] Required permissions are available and no broader permissions are assumed.
- [ ] Risks, data sensitivity, and external destinations are understood.
- [ ] Acceptance criteria and verification plan are defined.

### Before governance merge
- [ ] Exact diff reviewed by an authorized human.
- [ ] ADR and change classification present.
- [ ] No constitutional or invariant weakening is hidden in the change.
- [ ] Policy, role, intent, security, and invariant gates pass.
- [ ] Positive and negative tests cover the new controls.
- [ ] Approval evidence is recorded.
- [ ] Rollback and recovery are documented.
- [ ] Project state and audit trail are updated.

---
**Draft notice:** This Supplement is not effective until the parent Constitution is ratified and the required enforcement mapping is reviewed. It cannot independently activate or amend the Constitution.
