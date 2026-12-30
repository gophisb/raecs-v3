"""Tests for scripts/init.sh — one-command RAECS adoption.

The initializer must produce a repository that passes its own core gates
(policy, intent, health, security scan) without touching the adopting
project's existing files, and it must refuse unsafe re-initialization.
"""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from _fixtures import REPO_ROOT, combined, run_gate

INIT_SH = REPO_ROOT / "scripts" / "init.sh"


def make_target(dest: Path) -> Path:
    dest.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["git", "-C", str(dest), "init", "-q"], check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    subprocess.run(
        ["git", "-C", str(dest), "config", "user.name", "RAECS Gate Test"], check=True,
    )
    subprocess.run(
        ["git", "-C", str(dest), "config", "user.email", "raecs-test@example.invalid"],
        check=True,
    )
    (dest / "README.md").write_text("# Demo project\n", encoding="utf-8")
    (dest / "AGENTS.md").write_text("# Existing project instructions\nKeep these rules.\n", encoding="utf-8")
    subprocess.run(
        ["git", "-C", str(dest), "add", "-A"], check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    subprocess.run(
        ["git", "-C", str(dest), "commit", "-qm", "project baseline"], check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return dest


def run_init(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["bash", str(INIT_SH), *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
    )


class InitAdoptionTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="raecs-init-")
        self.addCleanup(self._tmp.cleanup)
        self.target = make_target(Path(self._tmp.name) / "demo-app")

    def test_init_produces_a_governed_repository(self) -> None:
        result = run_init("--project", "Demo App", "--purpose", "demo governance", str(self.target))
        self.assertEqual(result.returncode, 0, combined(result))
        self.assertIn("RAECS initialized: Demo App", combined(result))

        for required in (
            "AGENTS.md", "INVARIANTS.md", "RAECS_POLICY.yaml", "RAECS_INTENT.yaml",
            "RAECS_ROLES.yaml", "scripts/release-gate.sh", "scripts/init.sh",
            ".github/workflows/raecs.yml", "SKILLS/constitution/SKILL.md",
            "DECISIONS/ADR-TEMPLATE.md", "Makefile",
        ):
            self.assertTrue((self.target / required).is_file(), f"missing {required}")

        intent = (self.target / "RAECS_INTENT.yaml").read_text(encoding="utf-8")
        self.assertIn('purpose: "demo governance"', intent)
        self.assertIn('- "SKILLS/"', intent)

        # The adopting project's own files and agent instructions are never overwritten.
        self.assertEqual(
            (self.target / "README.md").read_text(encoding="utf-8"), "# Demo project\n"
        )
        self.assertEqual(
            (self.target / "AGENTS.md").read_text(encoding="utf-8"),
            "# Existing project instructions\nKeep these rules.\n",
        )

        # A fresh adoption starts unapproved.
        approval = (self.target / "EVALS/GOVERNANCE-APPROVAL.md").read_text(encoding="utf-8")
        self.assertIn("status: pending", approval)

    def test_init_smoke_gates_pass_in_target(self) -> None:
        result = run_init(str(self.target))
        self.assertEqual(result.returncode, 0, combined(result))
        for script in (
            "validate-policy.sh", "intent-check.sh", "health-check.sh", "security-scan.sh",
        ):
            gate = run_gate(self.target, script)
            self.assertEqual(
                gate.returncode, 0, f"{script} failed after init:\n{combined(gate)}"
            )

    def test_init_refuses_existing_governance_without_force(self) -> None:
        first = run_init(str(self.target))
        self.assertEqual(first.returncode, 0, combined(first))
        second = run_init(str(self.target))
        self.assertNotEqual(second.returncode, 0, combined(second))
        self.assertIn("already governed", combined(second))

    def test_init_force_reinitializes(self) -> None:
        first = run_init(str(self.target))
        self.assertEqual(first.returncode, 0, combined(first))
        forced = run_init("--force", str(self.target))
        self.assertEqual(forced.returncode, 0, combined(forced))

    def test_init_refuses_existing_intent_without_force(self) -> None:
        intent = self.target / "RAECS_INTENT.yaml"
        intent.write_text("project-owned intent\n", encoding="utf-8")
        result = run_init(str(self.target))
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("refusing to replace", combined(result))
        self.assertEqual(intent.read_text(encoding="utf-8"), "project-owned intent\n")
        self.assertFalse((self.target / "RAECS_POLICY.yaml").exists())

    def test_init_refuses_non_git_directory(self) -> None:
        plain = Path(self._tmp.name) / "not-a-repo"
        plain.mkdir()
        result = run_init(str(plain))
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("not the root of a Git working tree", combined(result))

    def test_init_requires_target_argument(self) -> None:
        result = run_init()
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("Usage:", combined(result))


    def test_init_supports_git_worktrees(self) -> None:
        worktree = Path(self._tmp.name) / "linked-worktree"
        subprocess.run(
            ["git", "-C", str(self.target), "worktree", "add", "-q", "-b", "linked-worktree-test", str(worktree)],
            check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        result = run_init(str(worktree))
        self.assertEqual(result.returncode, 0, combined(result))
        self.assertTrue((worktree / "RAECS_INTENT.yaml").is_file())

if __name__ == "__main__":
    unittest.main()
