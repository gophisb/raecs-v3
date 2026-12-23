---
name: specification
description: Convert confirmed requirements and repository understanding into a testable implementation specification.
source: Adapted from Matt Pocock's to-spec workflow, pinned to 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Specification — RAECS adaptation

Create a spec only after understanding the current repository and confirming material ambiguities.

## Required sections
- Problem and intended outcome
- User-visible behaviour and user stories
- Scope and explicit non-goals
- Acceptance criteria written so they can be verified
- Affected modules and interfaces (avoid premature file-by-file prescriptions)
- Data, compatibility, security, and permission implications
- Test seams and verification plan
- Risks, rollback, and unresolved assumptions

Use existing glossary terms and respect ADRs. Prefer the highest useful existing test seam; propose a new seam only when necessary and obtain agreement when it changes the interface.

Do not publish issues, modify files, or begin implementation as an implied consequence of writing a spec. The human decides the next step.
