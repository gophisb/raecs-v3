# Governance Change Approval

status: approved
approved_scope: "Stages 1-5 practical hardening and the v3.1.0 release: add the MIT license and declare it, add the positive/negative gate test suites including deliberate end-to-end gate-breaking tests, add the scripts/init.sh adoption initializer, restore and fix the evidence-chain and consensus gates required by policy and wire them into the release gate, upgrade CI to upload evidence on failed runs, document branch protection, add Makefile developer commands, bump the policy version to 3.1.0 with ADR-20261224-001, fix status-report evidence handling, remove security-scan persistence-pattern false positives on ordinary prose, populate real OPLOG and release-verification evidence, and record this approval, and the adversarial-review stage-4 remediation: fail-closed evidence-chain verification with verify-only release gating and an optional external head anchor, protected-path coverage for the gate machinery/tests/CI surfaces, and required-present enforcement for LICENSE."
approval_basis: "Explicit human request in the project conversation to develop RAECS in stages (2026-12-24), including the explicit reviewer instruction to continue to the next stage after the adversarial-test stage reported its findings."

This record does not replace code review, branch protection, key management, or formal certification.
