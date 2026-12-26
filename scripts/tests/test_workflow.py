"""Structural tests for .github/workflows/raecs.yml.

GitHub Actions cannot run inside the test suite, so these tests pin the
workflow properties the governance model depends on: full history for
scope resolution, the release gate as the required check, and evidence
upload on failed runs as well as successful ones.
"""
from __future__ import annotations

import unittest
from pathlib import Path

import yaml

from _fixtures import REPO_ROOT

WORKFLOW = REPO_ROOT / ".github" / "workflows" / "raecs.yml"


class WorkflowStructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = WORKFLOW.read_text(encoding="utf-8")
        cls.data = yaml.safe_load(cls.raw)

    def steps(self) -> list[dict]:
        return self.data["jobs"]["governance"]["steps"]

    def test_workflow_is_valid_yaml_with_gate_job(self) -> None:
        self.assertIn("jobs", self.data)
        self.assertIn("governance", self.data["jobs"])
        # YAML1.1 parses the bare `on` key as boolean True.
        self.assertTrue(True in self.data or "on" in self.data)
        triggers = self.data.get(True, self.data.get("on"))
        self.assertIn("push", triggers)
        self.assertIn("pull_request", triggers)

    def test_checkout_uses_full_history_for_scope_check(self) -> None:
        checkout = next(
            s for s in self.steps()
            if str(s.get("uses", "")).startswith("actions/checkout")
        )
        self.assertEqual(checkout.get("with", {}).get("fetch-depth"), 0)

    def test_release_gate_is_the_required_step(self) -> None:
        gate_steps = [
            s for s in self.steps() if "release-gate.sh" in str(s.get("run", ""))
        ]
        self.assertEqual(len(gate_steps), 1, "exactly one release-gate step required")

    def test_ci_installs_the_static_analysis_toolchain(self) -> None:
        install = next(
            s for s in self.steps()
            if "Install policy validator dependency" in str(s.get("name", ""))
        )
        script = str(install.get("run", ""))
        for tool in ("shellcheck", "pyyaml", "bandit", "pip-audit", "semgrep"):
            self.assertIn(tool, script, f"CI must install {tool}")

    def test_evidence_is_uploaded_even_when_the_gate_fails(self) -> None:
        conditional = [
            s for s in self.steps() if str(s.get("if", "")) == "always()"
        ]
        self.assertGreaterEqual(len(conditional), 2, "collect + upload must both be always()")
        upload = next(
            s for s in self.steps()
            if str(s.get("uses", "")).startswith("actions/upload-artifact")
        )
        self.assertIn("raecs-evidence-", str(upload.get("with", {}).get("name", "")))
        collect = next(s for s in self.steps() if "Collect evidence" in str(s.get("name", "")))
        self.assertIn("EVIDENCE_CHAIN", str(collect.get("run", "")))

    def test_workflow_token_is_read_only_and_chain_anchor_is_wired(self) -> None:
        permissions = self.data.get("permissions", {})
        self.assertEqual(permissions.get("contents"), "read")
        gate_steps = [
            s for s in self.steps() if "release-gate.sh" in str(s.get("run", ""))
        ]
        self.assertEqual(len(gate_steps), 1)
        env = gate_steps[0].get("env", {})
        self.assertIn("RAECS_EVIDENCE_CHAIN_EXPECTED_HEAD", env)
        self.assertIn("RAECS_GOVERNANCE_ALLOWED_SIGNERS_SHA256", env)

    def test_concurrent_runs_on_the_same_ref_cancel(self) -> None:
        concurrency = self.data.get("concurrency", {})
        self.assertTrue(concurrency.get("cancel-in-progress"))


if __name__ == "__main__":
    unittest.main()
