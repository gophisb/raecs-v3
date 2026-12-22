---
name: diagnosing-bugs
description: Diagnose defects using a reproducible, minimal, red-capable feedback loop.
source: Adapted from Matt Pocock, mattpocock/skills at 6634aff3416b6cd9cc6ac825ab68349096ff35eb
---

# Diagnosing bugs — RAECS adaptation

## Safety first
Read the RAECS rules and relevant ADRs. Redact secrets from logs, commands, traces, screenshots, and reports. Do not expose credentials or private user data.

## Required diagnosis sequence
1. **Define the symptom:** restate the exact observed failure and expected behaviour.
2. **Build a feedback loop:** create or identify a test, command, request, or trace that can fail on this specific symptom.
3. **Reproduce:** run the loop and preserve redacted evidence.
4. **Minimise:** remove inputs and steps one at a time until only failure-essential conditions remain.
5. **Hypothesise:** list 3–5 ranked, falsifiable explanations before testing them.
6. **Discriminate:** run the smallest experiment that distinguishes the leading hypotheses.
7. **Fix:** make the smallest reversible change within approved scope.
8. **Regression proof:** rerun the original failing loop and relevant regression gates.
9. **Record:** capture root cause, evidence, changed paths, tests, and remaining uncertainty.

## Stop conditions
If no red-capable reproduction can be created, state what was attempted and request the minimum missing evidence or access. Do not invent a root cause or change code based only on speculation. Stop on any RAECS invariant violation or suspected secret exposure.
