---
name: domain-modeling
description: Establish precise domain language and record meaningful domain decisions.
source: Adapted from Matt Pocock, mattpocock/skills at 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Domain modeling — RAECS adaptation

1. Read existing glossary, requirements, architecture, and relevant ADRs before introducing terminology.
2. Identify ambiguous, overloaded, or conflicting domain terms; propose one precise meaning at a time.
3. Test the model against concrete normal, edge, and failure scenarios.
4. Compare stated domain behaviour with code and data structures; report contradictions rather than silently choosing one.
5. Add a glossary only when stable terms need to be shared across work; keep implementation details out of it.
6. Record only consequential, hard-to-reverse trade-offs as ADRs, with human approval where required.

Do not invent domain facts. Mark unresolved terms and assumptions explicitly.
