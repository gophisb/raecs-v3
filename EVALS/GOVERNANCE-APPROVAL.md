# Governance Change Approval

status: approved
base_sha: 357c86e95b9a896a827270a437657af7e9e9fefa
changes_sha256: 8e0a7fa60db170d074c7d89206dd6bd29e6cdf6bf7877d38a30b491faee3b3e7
approved_scope: "Bounded adoption and scanner hardening on fix/fail-closed-init-protection-clean: preserve existing project files and governance assets in scripts/init.sh by default; safely refuse replacement of an existing RAECS_INTENT.yaml unless --force is explicit; support Git linked worktrees; remove broad cleanup and chmod behavior; remove the optional file utility dependency from scripts/security-scan.sh using grep -I; add regression tests for preserving AGENTS.md, refusing intent replacement, and linked worktrees; update CHANGELOG.md. No changes to policy, invariants, signer allowlist, approval trust model, runtime permissions, or main."
approval_basis: "The repository owner explicitly instructed the assistant to continue after reviewing the exact four-file scope and the bounded hardening purpose on 2026-12-30. This record is limited to the base commit and protected-change digest above. It does not authorize unrelated changes or merging without successful required checks and review."

This approval is effective only when this exact record has a valid detached SSH signature in the raecs-governance namespace, verified against the trusted signer file on the base commit.
