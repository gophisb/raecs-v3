# RAECS v3.1.0 Requirements Baseline

## Purpose

This document defines the intended behavior of RAECS and keeps each requirement traceable to its governing rule, verification method, evidence, and gate. The continuous-improvement requirements extend the baseline without replacing existing policy or invariants.

## Requirement IDs

| ID | Requirement | Verification | Evidence | Gate |
|---|---|---|---|---|
| REQ-001 | RAECS governance boundaries shall be defined before governed execution. | Inspection | `RAECS_POLICY.yaml`, `RAECS_INTENT.yaml` | BLOCK |
| REQ-002 | Every governed task shall have an explicit scope and acceptance criteria before mutation. | Inspection | Task/intent record | BLOCK |
| REQ-003 | Mandatory invariants shall be checked before checkpoint/release acceptance. | Test | Gate output | BLOCK |
| REQ-004 | A PASS shall not be claimed for a verification activity that was not actually performed. | Inspection + test | Gate output/log | BLOCK |
| REQ-005 | Release acceptance shall require objective evidence produced by the verification activity, not a manually asserted status alone. | Test | Verification output | BLOCK |
| REQ-006 | A release baseline shall identify the exact repository state being accepted. | Inspection | Git commit/reference | BLOCK |
| REQ-007 | A change that fails a mandatory requirement shall stop the affected gate and remain unreleased until corrected or explicitly governed by an approved policy change. | Test | Failed gate output + decision record when material | BLOCK |
| REQ-008 | Requirement changes shall remain traceable to the governing policy/invariants and to their verification method. | Inspection | This file + referenced artifacts | BLOCK |
| REQ-009 | Learning records shall exclude secrets, credentials, raw session transcripts, and unauthorized personal data before indexing or reuse. | Privacy review + security scan | Redaction evidence and candidate record | BLOCK |
| REQ-010 | Every knowledge candidate shall satisfy actionable, generalizable, and non-obvious criteria. | Learning review | Candidate criteria record | BLOCK |
| REQ-011 | Every candidate shall retain provenance, objective evidence, applicability, and review/retirement metadata. | Schema validation + inspection | Candidate record and evidence references | BLOCK |
| REQ-012 | No candidate may become active knowledge without explicit human approval. | Approval audit | Human approval record | BLOCK |
| REQ-013 | Improvement proposals shall use a separate branch and pull request; self-approval and auto-merge are prohibited. | Git/PR review | PR metadata and review record | BLOCK |
| REQ-014 | Learning loops shall run outside active requests and shall not mutate in-flight task behavior. | Architecture and operational review | Scheduler/job configuration and audit log | BLOCK |
| REQ-015 | Semantic indexes shall remain derived, rebuildable, and subordinate to approved source records and current policy. | Design review + retrieval test | Index rebuild/evaluation evidence | BLOCK |

## Verification vocabulary

- **Verification**: evidence that the implemented system satisfies the stated requirement.
- **Validation**: evidence that the requirement itself serves the intended RAECS mission/purpose.
- **Objective evidence**: an artifact produced by an actual verification activity and tied to the evaluated repository state.
- **Baseline**: an explicitly identified repository state accepted as the reference for a governed decision.

## Traceability rule

A requirement is not considered complete merely because its text exists.

For a requirement to be **implemented**, RAECS must be able to identify:

1. the requirement;
2. the governing rule/invariant, where applicable;
3. the verification method;
4. the evidence produced;
5. the repository state to which that evidence applies;
6. the gate that consumes the result.

## Scope boundary

The current V3.1.0 change establishes governance and architecture requirements. Query collectors, session-log adapters, schedulers, semantic indexes, and automatic PR drafting are not implemented by this document and must be tracked and verified as separate tasks.
