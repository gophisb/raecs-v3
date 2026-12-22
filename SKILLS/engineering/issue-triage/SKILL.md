---
name: issue-triage
description: Classify incoming bugs and feature requests and turn them into clear, evidence-backed engineering briefs.
source: Adapted from Matt Pocock's triage workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Issue triage — RAECS adaptation

## Classification
Assign one category:
- bug — observed behaviour is broken or incorrect.
- enhancement — requested new or improved behaviour.

Assign one state:
- needs-triage — insufficiently assessed.
- needs-info — a specific missing fact blocks a reliable decision.
- ready-for-agent — scope and acceptance criteria are testable.
- ready-for-human — requires a human decision, sensitive access, or manual action.
- wontfix — explicitly rejected with a reason.

## Procedure
1. Read the report, relevant code, logs, and existing issues when accessible.
2. Separate observed facts, reporter claims, reproduction steps, assumptions, and missing evidence.
3. For bugs, attempt a safe reproduction or specify the minimum evidence needed.
4. For enhancements, clarify user outcome, constraints, non-goals, and acceptance criteria.
5. Identify security, privacy, data-loss, permission, and compatibility risks.
6. Produce an agent-ready brief only when the scope is bounded and verifiable.
7. Recommend a category/state and explain the evidence behind it.

## Guardrails
Do not post comments, change labels, assign work, close issues, or transition tracker state unless the user explicitly authorizes that action and the connected tracker supports it. Never include secrets or personal data in a public brief.
