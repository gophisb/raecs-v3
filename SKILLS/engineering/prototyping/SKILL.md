---
name: prototyping
description: Build a disposable prototype to answer one explicit design or behaviour question.
source: Adapted from Matt Pocock's prototype workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Prototyping — RAECS adaptation

## Entry conditions
The user explicitly asks for a prototype or approves a proposed prototype. State the single question it must answer.

## Procedure
1. Inspect repository conventions and choose an isolated scratch location or dedicated throwaway branch.
2. Mark every artifact clearly as PROTOTYPE / NOT FOR PRODUCTION.
3. Keep state in memory by default; use only disposable data stores when persistence is essential to the question.
4. Minimise dependencies, abstractions, styling, and error handling; the prototype must remain easy to run and discard.
5. Expose the relevant state and observations so the human can evaluate the result.
6. Record the question, setup, observations, limitations, and decision the prototype supports.
7. Keep validated decisions in the approved spec/ADR; never promote prototype code automatically.

## Guardrails
- Never prototype directly over stable production code or data.
- No external network, credentials, paid services, or irreversible side effects unless separately approved.
- Do not add prototype files to main or production release by default.
- Clean up only the prototype's own isolated artifacts, and only within the approved scope.
