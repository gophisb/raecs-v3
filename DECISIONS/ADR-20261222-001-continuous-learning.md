# ADR: Governed Continuous Learning and Improvement

- Status: ACCEPTED
- Date: 2026-12-22
- Decision ID: ADR-20261222-001
- Owner: human owner
- Related task: RAECS-303

## Context

RAECS already records operations in `OPLOG/`, failures and lessons through AARs, and significant decisions through ADRs. It does not yet define a governed process for turning repeated successful human queries and recurring agent failures into reusable, searchable knowledge and reviewed improvement proposals.

The Qubot pattern provides two useful ideas: a periodic query-knowledge curation loop and a periodic session-quality review loop. RAECS must adapt these as governance capabilities, not as unrestricted self-modification.

## Constraints

- Scope: define the learning lifecycle and its control boundaries inside RAECS V3.
- Security: never ingest secrets, credentials, private data, or unredacted session content into a learning store.
- Compatibility: preserve the existing policy, invariant, evidence, and human-authority model.
- Reversibility: every accepted memory item and improvement proposal must have provenance, review status, and a retirement path.
- Runtime boundary: this ADR does not claim that collection, scheduling, embeddings, or PR automation are already implemented.

## Options considered

1. Allow agents to update their own memory and instructions directly.
2. Add periodic learning loops with automatic activation and automatic merge.
3. Add a governed, propose-only learning lifecycle with explicit privacy, evidence, review, and verification gates.

## Decision

Adopt option 3 as the RAECS Continuous Learning & Improvement capability.

The capability has two independent, out-of-request review loops:

1. **Query knowledge curation:** periodically collect eligible human-authored successful queries, remove duplicates and automated/noisy entries, redact sensitive content, and create a concise natural-language description of the problem each query solves. Semantic indexing may be used as a derived search index; the curated record remains the auditable source.
2. **Failure-pattern review:** periodically analyze sanitized operational/session evidence for recurring failures, retries, and user corrections. A recurring pattern may produce one bounded improvement proposal with evidence and acceptance tests.

A knowledge candidate is eligible only when it is all of the following:
- actionable and expected to change a future decision or action;
- generalizable beyond one isolated example;
- non-obvious and not already covered by existing policy or knowledge.

Eligibility alone is insufficient. Each candidate also requires provenance, objective evidence, a privacy/redaction review, a conflict check against current policy/invariants, and explicit human approval before becoming active knowledge.

Improvement proposals must use a separate branch and pull request. Human review and the existing RAECS verification gates are mandatory. No agent may auto-approve, auto-merge, alter governance boundaries, or change active behavior during an in-flight task.

This is a governance and architecture decision for RAECS V3. Runtime collectors, schedulers, embedding providers, storage adapters, and GitHub PR automation remain separate implementation tasks and must not be represented as operational until implemented and tested.

## Consequences

### Positive
- Converts OPLOG/AAR evidence into reusable knowledge without replacing existing audit records.
- Reduces repeated mistakes while preserving human authority.
- Enables semantic retrieval without making embeddings the source of truth.
- Makes learning measurable, reviewable, reversible, and security-bounded.

### Negative / risks
- Requires careful redaction and data minimization.
- Periodic analysis and human review add operational work.
- Semantic retrieval can return irrelevant or stale knowledge and must be evaluated.
- No improvement is guaranteed until runtime adapters and evaluation datasets exist.

## Verification

- Verify the two loops, candidate criteria, privacy controls, and human-approval boundaries are documented.
- Verify every proposed memory item has evidence and provenance.
- Verify no automatic activation, governance mutation, or PR merge path is authorized.
- Before runtime implementation, add schema/validator tests, negative privacy tests, retrieval-quality evaluations, and rollback tests.
- Do not claim accuracy or latency improvements without measured baseline and post-change evidence.

## Approval

- Human approver: user
- Date: 2026-12-22
