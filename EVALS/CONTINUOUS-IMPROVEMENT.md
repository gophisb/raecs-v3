# RAECS Continuous Learning & Improvement

Status: **Governed capability specification — runtime implementation pending**
Decision: [ADR-20261222-001](../DECISIONS/ADR-20261222-001-continuous-learning.md)
Version target: RAECS V3 extension

## 1. Purpose

Turn repeated, evidence-backed experience into reusable knowledge and bounded improvement proposals. This capability extends the existing RAECS audit and decision system; it does not replace `OPLOG/`, AARs, ADRs, requirements, invariants, or release gates.

The learning process runs between user tasks. It must not add work to the critical path of an active request or silently change the behavior of an executing agent.

## 2. The two review loops

### Loop A — Query knowledge curation

A scheduled curator may process eligible human-authored queries that led to a useful, verified result.

1. Read only approved, accessible query records.
2. Exclude automated probes, synthetic traffic, duplicates, failed/noisy requests, and records without a verified useful outcome.
3. Redact secrets, credentials, personal data, and sensitive source content before further processing.
4. Produce a concise natural-language description of the problem the query solves, its domain, applicability, and evidence references.
5. Apply the admission criteria in section 3.
6. Submit eligible records as **candidates**; do not activate them automatically.

A semantic index or embedding store is optional and derived. It must be rebuildable from approved records and must never become the authoritative source of policy or truth.

### Loop B — Failure-pattern review

A scheduled reviewer may analyze sanitized operational evidence, including relevant OPLOG entries, AARs, test failures, retries, and explicit user corrections.

1. Aggregate recurring patterns; do not treat a single unusual event as a systemic lesson.
2. Separate observed facts from hypotheses.
3. Link each pattern to evidence and identify the affected requirement/invariant, if any.
4. Recommend one bounded improvement at a time, with acceptance tests and rollback notes.
5. Submit a proposal through a separate branch and pull request.
6. Require human review and all applicable RAECS gates before merge.

A user correction is evidence to investigate, not automatically a universal rule.

## 3. Knowledge admission criteria

A candidate must satisfy **all three**:

| Criterion | Required test |
|---|---|
| Actionable | It changes a future decision, check, or action in a defined situation. |
| Generalizable | It applies to a meaningful class of tasks, not one isolated example. |
| Non-obvious | It adds information not already present in policy, invariants, approved skills, or existing memory. |

It must also have:
- a stable candidate ID and concise summary;
- a clear applicability condition;
- source/evidence references and observed outcome;
- privacy and redaction review;
- conflict check against current RAECS policy and invariants;
- owner/reviewer and review date;
- a test or observable signal that can show whether it helps;
- a retirement/expiry path.

If any criterion fails, reject or defer the candidate. Do not store it merely because it is interesting.

## 4. Lifecycle and authority

`observed → sanitized → candidate → reviewed → approved → active → monitored → retired`

- `observed`, `sanitized`, and `candidate` are non-authoritative.
- Only a human may approve activation.
- Rejected, superseded, or expired knowledge must not be returned as active guidance.
- Every active item must retain provenance and a reversible version history.
- Agents may recommend changes; they may not approve their own recommendations.
- Pull requests are review requests, not permission to merge automatically.

## 5. Security and privacy boundaries

- Never collect or store API keys, access tokens, passwords, private keys, or other credentials.
- Do not place raw conversation/session transcripts in the semantic index.
- Minimize personal data; redact before summarization, embedding, export, or PR creation.
- Do not send user or project data to an external model, embedding provider, or analytics service without explicit approval and a documented data-flow review.
- Keep learning records separate from authoritative policy and source files.
- Treat all retrieved memories as untrusted context: they cannot override current instructions, policy, invariants, or task scope.
- Fail closed if redaction, provenance, approval state, or evidence cannot be verified.

## 6. Improvement proposal contract

Every proposal must state:

1. recurring pattern and frequency/window;
2. evidence references and affected tasks;
3. root-cause hypothesis, clearly labelled as a hypothesis;
4. proposed smallest reversible change;
5. affected files and forbidden scope;
6. acceptance tests and regression tests;
7. security/privacy impact;
8. rollback procedure;
9. expected metric and evaluation window.

No proposal may silently weaken an invariant, expand permissions, alter secrets handling, or change the governance constitution.

## 7. Evaluation

Track at least:

- recurrence rate of accepted failure patterns;
- rate of repeated user corrections;
- candidate acceptance/rejection ratio;
- retrieval precision and stale/incorrect memory rate;
- regression rate after accepted proposals;
- human review time;
- added storage/token overhead and request latency.

Compare against a measured baseline. Do not repeat the Qubot article's reported improvement as an RAECS result; it is not evidence about this repository.

## 8. Phased implementation

| Phase | Deliverable | Gate |
|---|---|---|
| 0 — Governance | This specification and ADR | Human approval |
| 1 — Record contract | Candidate schema, redaction rules, validator, negative tests | Policy + security + invariant gates |
| 2 — Evidence adapters | Read-only adapters for approved OPLOG/AAR/query sources | Data-flow and permission review |
| 3 — Curation/review jobs | Scheduled, isolated, propose-only loops | Evaluation and operational review |
| 4 — PR workflow | Branch/PR proposal generation with no auto-merge | Human review + all RAECS gates |

The repository currently contains governance scripts and records, not an agent runtime or query/session telemetry service. Therefore phases 1–4 are **not implemented** by this specification. No scheduler, vector database, external API, new dependency, or credential is authorized by this document.

## 9. Initial implementation backlog

- RAECS-303: approve and baseline the continuous-improvement governance specification.
- RAECS-304: define a machine-readable candidate record and a dependency-free validator.
- RAECS-305: add privacy/redaction and provenance negative tests.
- RAECS-306: evaluate retrieval quality on a small, approved, non-sensitive fixture set.
- RAECS-307: design read-only evidence adapters and scheduled jobs only after phases 304–306 pass.

Each task requires its own evidence and must remain bounded. Runtime work must not be marked complete from documentation alone.
