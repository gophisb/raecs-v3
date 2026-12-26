"""Positive RAECS gate tests.

Every gate must PASS on a clean, fully committed tree. These tests run the
real scripts against a fixture copy of the repository, so they verify the
same commands that release-gate.sh and CI execute.

release-gate tests set RAECS_NESTED_GATE=1: the gate itself runs unittest
discovery, so without that marker a gate run would recurse into itself.
"""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from _fixtures import (
    combined,
    make_clean_repo,
    nested_gate_active,
    run_gate,
    run_python_gate,
)


class CleanTreeGateTests(unittest.TestCase):
    """All gates pass on a pristine fixture repository."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory(prefix="raecs-positive-")
        cls.repo = make_clean_repo(dest=Path(cls._tmp.name) / "repo")

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def gate(self, script: str, *args: str, extra_env=None, timeout: int = 300):
        result = run_gate(self.repo, script, *args, extra_env=extra_env, timeout=timeout)
        self.assertEqual(
            result.returncode, 0, f"{script} must pass on a clean tree:\n{combined(result)}"
        )
        return result

    # -- documentation and policy gates -------------------------------------
    def test_requirements_traceability(self) -> None:
        result = self.gate("requirements-check.sh")
        self.assertIn("RAECS REQUIREMENTS TRACEABILITY: PASS", combined(result))

    def test_validate_policy(self) -> None:
        result = self.gate("validate-policy.sh")
        self.assertIn("Policy structure: VALID", combined(result))

    def test_health_check(self) -> None:
        result = self.gate("health-check.sh")
        self.assertIn("RAECS health: PASS", combined(result))

    def test_intent_check(self) -> None:
        result = self.gate("intent-check.sh")
        self.assertIn("intent manifest structure valid", combined(result))

    def test_permissions_check(self) -> None:
        result = self.gate("permissions-check.sh")
        self.assertIn("role and separation-of-duties policy valid", combined(result))

    # -- security and integrity gates ---------------------------------------
    def test_security_scan(self) -> None:
        result = self.gate("security-scan.sh")
        self.assertIn("SECURITY scan passed", combined(result))

    def test_secrets_audit(self) -> None:
        self.gate("secrets-audit.sh")

    def test_git_integrity(self) -> None:
        result = self.gate("git-integrity.sh")
        self.assertIn("Git integrity passed", combined(result))

    def test_sandbox_preflight(self) -> None:
        self.gate("sandbox-preflight.sh")

    def test_sandbox_exec_when_available(self) -> None:
        preflight = run_gate(self.repo, "sandbox-preflight.sh")
        if "sandbox available" not in combined(preflight):
            self.skipTest("namespace sandbox unavailable on this host")
        self.gate("sandbox-exec.sh", "true")

    def test_static_analysis(self) -> None:
        self.gate("static-analysis.sh")

    def test_dependency_audit(self) -> None:
        self.gate("dependency-audit.sh")

    def test_verify_invariants(self) -> None:
        result = self.gate("verify-invariants.sh", "--quiet")
        self.assertNotIn("VIOLATION", combined(result))

    # -- artifact and evidence gates ----------------------------------------
    def test_artifact_integrity_roundtrip(self) -> None:
        result = self.gate("artifact-integrity.sh")
        self.assertIn("create/verify passed", combined(result))

    def test_objective_evidence_generate_and_verify(self) -> None:
        self.gate("objective-evidence.sh")
        result = self.gate("verify-objective-evidence.sh")
        self.assertIn("OBJECTIVE EVIDENCE VERIFICATION: PASS", combined(result))

    def test_evidence_export(self) -> None:
        result = self.gate("evidence-export.sh")
        self.assertIn("Evidence bundle:", combined(result))

    def test_aar_generation(self) -> None:
        # Unique task id: fixture repositories may already contain an AAR
        # copied from an outer run, and aar.sh must never overwrite records.
        import uuid

        task_id = f"TEST-AAR-{uuid.uuid4().hex[:8]}"
        result = self.gate("aar.sh", task_id, "MEDIUM")
        self.assertIn("AAR created:", combined(result))

    # -- reporting and workflow gates ---------------------------------------
    def test_status_report(self) -> None:
        # Status verification is fail-closed: initialize/record the chain
        # explicitly first, as an operator would before a release check.
        self.gate("evidence-chain.sh", "record")
        result = self.gate("status-report.sh")
        output = combined(result)
        self.assertIn("RAECS OPERATIONAL STATUS", output)
        self.assertIn("evidence:", output)
        # Regression guard: a missing evidence-chain helper must degrade to a
        # clean status value, never to a raw shell error.
        self.assertNotIn("No such file or directory", output)
        self.assertNotIn("INVALID", output)

    def test_checkpoint(self) -> None:
        result = self.gate("checkpoint.sh", "TEST-POS", "positive gate fixture checkpoint")
        self.assertIn("CHECKPOINT VERIFIED", combined(result))

    def test_scope_check_passes_with_no_changes(self) -> None:
        result = run_python_gate(self.repo, "scripts/scope_check.py")
        self.assertEqual(result.returncode, 0, combined(result))
        self.assertIn("Result: PASS", combined(result))

    def test_release_gate_full_pass(self) -> None:
        if nested_gate_active():
            self.skipTest("already running inside a release gate")
        # The release gate verifies (never records) the chain, so a clean
        # tree must have an initialized, current chain before the gate run.
        self.gate("evidence-chain.sh", "record")
        result = self.gate(
            "release-gate.sh",
            extra_env={"RAECS_NESTED_GATE": "1"},
            timeout=900,
        )
        output = combined(result)
        self.assertIn("RELEASE GATE: PASS", output)
        self.assertIn("18/18", output)


if __name__ == "__main__":
    unittest.main()
