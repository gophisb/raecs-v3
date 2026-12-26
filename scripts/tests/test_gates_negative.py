"""Negative RAECS gate tests — proof that gates fail closed.

Each test tampers with a fixture copy of the repository and asserts that
the affected gate refuses to pass. Together with the positive suite this
is the executable evidence for the RAECS claim: a failed mandatory gate
blocks checkpoint/release.

SECURITY NOTE: this file intentionally creates hostile fixtures (hidden
files, unapproved executables, escaping symlinks, fake secrets). All of
them are created inside temporary directories, never in the live
repository, and dangerous-looking strings are assembled by concatenation
so the repository's own security-scan cannot flag this source file.
"""
from __future__ import annotations

import os
import shutil
import tempfile
import unittest
from pathlib import Path

from _fixtures import (
    combined,
    make_clean_repo,
    nested_gate_active,
    run_gate,
    run_git,
    run_python_gate,
)


class NegativeGateTests(unittest.TestCase):
    """Every gate must fail when its contract is violated."""

    def fixture(self) -> Path:
        holder = Path(tempfile.mkdtemp(prefix="raecs-negative-"))
        self.addCleanup(shutil.rmtree, holder, ignore_errors=True)
        return make_clean_repo(dest=holder / "repo")

    # -- health and policy ---------------------------------------------------
    def test_health_check_fails_when_governance_file_missing(self) -> None:
        repo = self.fixture()
        (repo / "INVARIANTS.md").unlink()
        result = run_gate(repo, "health-check.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("missing: INVARIANTS.md", combined(result))
        self.assertIn("RAECS health: FAIL", combined(result))

    def test_validate_policy_fails_on_malformed_yaml(self) -> None:
        repo = self.fixture()
        (repo / "RAECS_POLICY.yaml").write_text("version: [broken\n", encoding="utf-8")
        result = run_gate(repo, "validate-policy.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("YAML parse error", combined(result))

    def test_validate_policy_fails_when_sections_missing(self) -> None:
        repo = self.fixture()
        (repo / "RAECS_POLICY.yaml").write_text(
            'version: "3.0.0"\nstatus: final\n', encoding="utf-8"
        )
        result = run_gate(repo, "validate-policy.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("Missing required sections", combined(result))

    def test_permissions_check_fails_when_roles_missing(self) -> None:
        repo = self.fixture()
        (repo / "RAECS_ROLES.yaml").write_text(
            'version: "1"\n'
            "default_role: observer\n"
            "roles:\n"
            "  observer:\n"
            "    may: [read]\n"
            "    approval_required_for: [mutate]\n"
            "separation_of_duties:\n"
            "  governance_change_requires_human: true\n"
            "  release_requires_distinct_reviewer: true\n",
            encoding="utf-8",
        )
        result = run_gate(repo, "permissions-check.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("Missing roles", combined(result))

    def test_requirements_check_fails_when_requirement_missing(self) -> None:
        repo = self.fixture()
        req = repo / "REQUIREMENTS.md"
        lines = [
            line for line in req.read_text(encoding="utf-8").splitlines()
            if "REQ-008" not in line
        ]
        req.write_text("\n".join(lines) + "\n", encoding="utf-8")
        result = run_gate(repo, "requirements-check.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("Missing requirement: REQ-008", combined(result))

    # -- intent and scope ----------------------------------------------------
    def test_intent_check_fails_when_fields_missing(self) -> None:
        repo = self.fixture()
        (repo / "RAECS_INTENT.yaml").write_text('version: "1"\n', encoding="utf-8")
        result = run_gate(repo, "intent-check.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("Missing intent fields", combined(result))

    def test_scope_check_fails_closed_without_intent_manifest(self) -> None:
        repo = self.fixture()
        (repo / "RAECS_INTENT.yaml").unlink()
        result = run_python_gate(repo, "scripts/scope_check.py")
        self.assertEqual(result.returncode, 2, combined(result))
        self.assertIn("FAIL CLOSED", combined(result))

    def test_scope_check_fails_closed_on_wildcard_intent(self) -> None:
        repo = self.fixture()
        (repo / "RAECS_INTENT.yaml").write_text(
            'allowed_paths:\n  - "scripts/*"\n', encoding="utf-8"
        )
        result = run_python_gate(repo, "scripts/scope_check.py")
        self.assertEqual(result.returncode, 2, combined(result))
        self.assertIn("wildcards", combined(result))

    def test_scope_check_blocks_out_of_scope_file(self) -> None:
        repo = self.fixture()
        (repo / "outside-scope.txt").write_text("should be blocked\n", encoding="utf-8")
        result = run_python_gate(repo, "scripts/scope_check.py")
        self.assertEqual(result.returncode, 1, combined(result))
        self.assertIn("outside-scope.txt", combined(result))
        self.assertIn("Result: FAIL", combined(result))

    # -- security scan -------------------------------------------------------
    def test_security_scan_flags_hidden_file(self) -> None:
        repo = self.fixture()
        (repo / ".sneaky-file").write_text("not on the hidden-file allowlist\n", encoding="utf-8")
        result = run_gate(repo, "security-scan.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("HIDDEN_FILE", combined(result))
        self.assertIn(".sneaky-file", combined(result))

    def test_security_scan_flags_unapproved_executable(self) -> None:
        repo = self.fixture()
        rogue = repo / "scripts" / "rogue-helper.sh"
        rogue.write_text("#!/usr/bin/env bash\ntrue\n", encoding="utf-8")
        os.chmod(rogue, 0o755)
        result = run_gate(repo, "security-scan.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("UNAPPROVED_EXECUTABLE", combined(result))
        self.assertIn("rogue-helper.sh", combined(result))

    def test_security_scan_flags_escaping_symlink(self) -> None:
        repo = self.fixture()
        os.symlink("../../etc/passwd", repo / "escape-link")
        result = run_gate(repo, "security-scan.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("SYMLINK", combined(result))

    # -- invariants and git integrity ---------------------------------------
    def test_verify_invariants_fails_without_oplog(self) -> None:
        repo = self.fixture()
        shutil.rmtree(repo / "OPLOG")
        result = run_gate(repo, "verify-invariants.sh", "--quiet")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("INV-U010", combined(result))

    def test_verify_invariants_detects_secret_in_untracked_file(self) -> None:
        repo = self.fixture()
        # Assembled so the literal pattern never appears in this source file.
        fake_secret = "API" + "_KEY=" + "fixture-value-not-a-real-secret"
        (repo / "scratch-note.txt").write_text(fake_secret + "\n", encoding="utf-8")
        result = run_gate(repo, "verify-invariants.sh", "--quiet")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("INV-U004", combined(result))

    def test_git_integrity_blocks_protected_change_without_approval(self) -> None:
        repo = self.fixture()
        approval = repo / "EVALS" / "GOVERNANCE-APPROVAL.md"
        approval.write_text(
            approval.read_text(encoding="utf-8").replace(
                "status: approved", "status: pending"
            ),
            encoding="utf-8",
        )
        run_git(repo, "add", "-A")
        # Nested runs may copy a fixture whose approval is already pending;
        # only commit when the withdrawal actually changed something.
        if run_git(repo, "diff", "--cached", "--quiet", check=False).returncode != 0:
            run_git(repo, "commit", "-qm", "withdraw governance approval")
        with (repo / "AGENTS.md").open("a", encoding="utf-8") as handle:
            handle.write("\nUnauthorized edit attempt.\n")
        result = run_gate(repo, "git-integrity.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("PROTECTED_CHANGE", combined(result))
        self.assertIn("AGENTS.md", combined(result))

    def test_git_integrity_blocks_release_gate_change_without_approval(self) -> None:
        repo = self.fixture()
        approval = repo / "EVALS" / "GOVERNANCE-APPROVAL.md"
        approval.write_text(
            approval.read_text(encoding="utf-8").replace(
                "status: approved", "status: pending"
            ),
            encoding="utf-8",
        )
        run_git(repo, "add", "-A")
        if run_git(repo, "diff", "--cached", "--quiet", check=False).returncode != 0:
            run_git(repo, "commit", "-qm", "withdraw governance approval")
        gate = repo / "scripts" / "release-gate.sh"
        with gate.open("a", encoding="utf-8") as handle:
            handle.write("\n# unauthorized gate edit attempt\n")
        result = run_gate(repo, "git-integrity.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("PROTECTED_CHANGE", combined(result))
        self.assertIn("scripts/release-gate.sh", combined(result))

    def test_git_integrity_rejects_forged_approval_and_env_bypass(self) -> None:
        repo = self.fixture()
        approval = repo / "EVALS" / "GOVERNANCE-APPROVAL.md"
        with approval.open("a", encoding="utf-8") as handle:
            handle.write("\nForged approval extension.\n")
        with (repo / "AGENTS.md").open("a", encoding="utf-8") as handle:
            handle.write("\nUnauthorized edit attempt.\n")
        result = run_gate(repo, "git-integrity.sh")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("PROTECTED_CHANGE", combined(result))
        self.assertIn("valid signed governance approval", combined(result))
        env_result = run_gate(
            repo,
            "git-integrity.sh",
            extra_env={"RAECS_GOVERNANCE_APPROVED": "1"},
        )
        self.assertNotEqual(env_result.returncode, 0, combined(env_result))

    # -- artifacts and workflows --------------------------------------------
    def test_artifact_sign_detects_tampering(self) -> None:
        repo = self.fixture()
        holder = Path(tempfile.mkdtemp(prefix="raecs-artifact-"))
        self.addCleanup(shutil.rmtree, holder, ignore_errors=True)
        artifact = holder / "artifact.bin"
        artifact.write_bytes(b"original content")
        created = run_gate(repo, "artifact-sign.sh", "create", str(artifact))
        self.assertEqual(created.returncode, 0, combined(created))
        artifact.write_bytes(b"tampered content")
        verified = run_gate(repo, "artifact-sign.sh", "verify", str(artifact))
        self.assertNotEqual(verified.returncode, 0, combined(verified))

    def test_aar_refuses_to_overwrite_existing_record(self) -> None:
        repo = self.fixture()
        first = run_gate(repo, "aar.sh", "TEST-OVERWRITE", "MEDIUM")
        self.assertEqual(first.returncode, 0, combined(first))
        second = run_gate(repo, "aar.sh", "TEST-OVERWRITE", "MEDIUM")
        self.assertNotEqual(second.returncode, 0, combined(second))
        self.assertIn("Refusing to overwrite existing AAR", combined(second))

    # -- release gate end-to-end --------------------------------------------
    def test_release_gate_blocks_on_corrupt_policy(self) -> None:
        if nested_gate_active():
            self.skipTest("already running inside a release gate")
        repo = self.fixture()
        (repo / "RAECS_POLICY.yaml").write_text("version: [broken\n", encoding="utf-8")
        result = run_gate(
            repo,
            "release-gate.sh",
            extra_env={"RAECS_NESTED_GATE": "1"},
            timeout=900,
        )
        output = combined(result)
        self.assertNotEqual(result.returncode, 0, output)
        self.assertNotIn("RELEASE GATE: PASS", output)
        self.assertIn("2/18 policy validation", output)

    def test_release_gate_blocks_on_scope_violation(self) -> None:
        if nested_gate_active():
            self.skipTest("already running inside a release gate")
        repo = self.fixture()
        (repo / "unauthorized-change.txt").write_text(
            "outside the approved intent allowlist\n", encoding="utf-8"
        )
        result = run_gate(
            repo,
            "release-gate.sh",
            extra_env={"RAECS_NESTED_GATE": "1"},
            timeout=900,
        )
        output = combined(result)
        self.assertNotEqual(result.returncode, 0, output)
        self.assertNotIn("RELEASE GATE: PASS", output)
        self.assertIn("5/18 changed-path scope enforcement", output)
        self.assertIn("unauthorized-change.txt", output)
        self.assertIn("Result: FAIL", output)

    def test_release_gate_blocks_on_tampered_evidence_chain(self) -> None:
        """Step15 must fail the whole gate when the evidence chain is broken."""
        if nested_gate_active():
            self.skipTest("already running inside a release gate")
        repo = self.fixture()
        recorded = run_gate(repo, "evidence-chain.sh", "record")
        self.assertEqual(recorded.returncode, 0, combined(recorded))
        chain = repo / "EVALS" / "EVIDENCE_CHAIN.sha256"
        lines = chain.read_text(encoding="utf-8").splitlines()
        entry, snap = lines[0].split()
        flipped = ("0" if entry[0] != "0" else "1") + entry[1:]
        lines[0] = f"{flipped} {snap}"
        chain.write_text("\n".join(lines) + "\n", encoding="utf-8")
        result = run_gate(
            repo,
            "release-gate.sh",
            extra_env={"RAECS_NESTED_GATE": "1"},
            timeout=900,
        )
        output = combined(result)
        self.assertNotEqual(result.returncode, 0, output)
        self.assertNotIn("RELEASE GATE: PASS", output)
        self.assertIn("15/18 evidence chain", output)
        self.assertIn("tamper", output)

    def test_release_gate_blocks_on_withdrawn_approval(self) -> None:
        """Step16 consensus must fail when a protected file changes without approval."""
        if nested_gate_active():
            self.skipTest("already running inside a release gate")
        repo = self.fixture()
        approval = repo / "EVALS" / "GOVERNANCE-APPROVAL.md"
        approval.write_text(
            approval.read_text(encoding="utf-8").replace(
                "status: approved", "status: pending"
            ),
            encoding="utf-8",
        )
        # Record this deliberate evidence change so step 15 passes on
        # freshness/linkage and the withdrawal is judged at step 16.
        recorded = run_gate(repo, "evidence-chain.sh", "record")
        self.assertEqual(recorded.returncode, 0, combined(recorded))
        result = run_gate(
            repo,
            "release-gate.sh",
            extra_env={"RAECS_NESTED_GATE": "1"},
            timeout=900,
        )
        output = combined(result)
        self.assertNotEqual(result.returncode, 0, output)
        self.assertNotIn("RELEASE GATE: PASS", output)
        self.assertIn("16/18 triple consensus", output)
        self.assertIn("consensus failed", output)
        self.assertIn("PROTECTED_CHANGE", output)


if __name__ == "__main__":
    unittest.main()
