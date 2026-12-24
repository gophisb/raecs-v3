import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1] / "scripts/git-integrity.sh"


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=root, text=True, capture_output=True, check=True
    )
    return result.stdout.strip()


class GitIntegrityApprovalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "scripts").mkdir()
        (self.root / "EVALS").mkdir()
        shutil.copy2(SOURCE, self.root / "scripts/git-integrity.sh")
        (self.root / "CONSTITUTION.md").write_text("baseline\n", encoding="utf-8")
        (self.root / "EVALS/CONSTITUTION-APPROVAL.md").write_text(
            "status: pending\n", encoding="utf-8"
        )
        git(self.root, "init", "-b", "base")
        git(self.root, "config", "user.name", "RAECS test")
        git(self.root, "config", "user.email", "raecs-test@example.invalid")
        git(self.root, "add", ".")
        git(self.root, "commit", "-m", "baseline")
        self.base_sha = git(self.root, "rev-parse", "HEAD")
        git(self.root, "update-ref", "refs/remotes/origin/base", self.base_sha)
        git(self.root, "switch", "-c", "feature")

    def tearDown(self):
        self.tmp.cleanup()

    def run_gate(self, approved=False):
        env = os.environ.copy()
        env["GITHUB_BASE_REF"] = "base"
        if approved:
            env["RAECS_GOVERNANCE_APPROVED"] = "1"
        else:
            env.pop("RAECS_GOVERNANCE_APPROVED", None)
        return subprocess.run(
            ["bash", "scripts/git-integrity.sh"],
            cwd=self.root,
            env=env,
            text=True,
            capture_output=True,
        )

    def change_constitution_and_commit(self):
        (self.root / "CONSTITUTION.md").write_text("changed\n", encoding="utf-8")
        git(self.root, "add", "CONSTITUTION.md")
        git(self.root, "commit", "-m", "change constitution")

    def test_unapproved_constitution_change_is_blocked(self):
        self.change_constitution_and_commit()
        result = self.run_gate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PROTECTED_CHANGE", result.stdout)

    def test_approval_flag_without_approval_record_is_blocked(self):
        self.change_constitution_and_commit()
        result = self.run_gate(approved=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PROTECTED_CHANGE", result.stdout)

    def test_approved_record_and_explicit_gate_allow_reviewed_change(self):
        (self.root / "EVALS/CONSTITUTION-APPROVAL.md").write_text(
            "status: approved\n", encoding="utf-8"
        )
        git(self.root, "add", "EVALS/CONSTITUTION-APPROVAL.md")
        git(self.root, "commit", "-m", "record human approval")
        self.base_sha = git(self.root, "rev-parse", "HEAD")
        git(self.root, "update-ref", "refs/remotes/origin/base", self.base_sha)
        git(self.root, "switch", "-c", "reviewed")
        self.change_constitution_and_commit()
        result = self.run_gate(approved=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_full_pr_diff_is_checked_not_only_last_commit(self):
        self.change_constitution_and_commit()
        (self.root / "README.md").write_text("ordinary change\n", encoding="utf-8")
        git(self.root, "add", "README.md")
        git(self.root, "commit", "-m", "later unrelated change")
        result = self.run_gate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PROTECTED_CHANGE", result.stdout)

    def test_non_governance_change_is_allowed(self):
        (self.root / "README.md").write_text("ordinary change\n", encoding="utf-8")
        git(self.root, "add", "README.md")
        git(self.root, "commit", "-m", "ordinary change")
        result = self.run_gate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
