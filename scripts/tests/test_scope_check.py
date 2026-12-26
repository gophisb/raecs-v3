"""Regression tests for scripts/scope_check.py."""
import subprocess
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scope_check import (
    ScopeCheckError,
    collect_changed_paths,
    find_missing_required_paths,
    is_path_allowed,
    validate_allowed_paths,
    validate_required_present_paths,
)


class AllowedPathTests(unittest.TestCase):
    def setUp(self):
        self.rules = validate_allowed_paths([
            "README.md",
            "scripts/",
            "SKILLS/engineering/",
        ])

    def test_exact_file_is_allowed(self):
        self.assertTrue(is_path_allowed("README.md", self.rules))

    def test_directory_prefix_allows_nested_files(self):
        self.assertTrue(is_path_allowed("scripts/tests/test_scope_check.py", self.rules))

    def test_directory_prefix_does_not_match_sibling_prefix(self):
        self.assertFalse(is_path_allowed("scripts-old/escape.py", self.rules))

    def test_unlisted_file_is_denied(self):
        self.assertFalse(is_path_allowed("android/app/build.gradle", self.rules))

    def test_traversal_candidate_is_denied(self):
        self.assertFalse(is_path_allowed("scripts/../outside.txt", self.rules))

    def test_required_present_paths_are_exact_files(self):
        self.assertEqual(
            validate_required_present_paths(["LICENSE", "README.md"]),
            ["LICENSE", "README.md"],
        )
        self.assertEqual(validate_required_present_paths(None), [])
        for invalid in (["docs/"], ["*.md"], ["LICENSE", "LICENSE"]):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ScopeCheckError):
                    validate_required_present_paths(invalid)

    def test_missing_required_paths_are_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("present\n", encoding="utf-8")
            self.assertEqual(
                find_missing_required_paths(root, ["README.md", "LICENSE"]),
                ["LICENSE"],
            )

    def test_wildcards_are_rejected(self):
        with self.assertRaises(ScopeCheckError):
            validate_allowed_paths(["scripts/**"])

    def test_absolute_and_parent_paths_are_rejected(self):
        for value in ("/tmp", "../outside", "scripts/../outside", "scripts\\escape"):
            with self.subTest(value=value):
                with self.assertRaises(ScopeCheckError):
                    validate_allowed_paths([value])


class ChangedPathCollectionTests(unittest.TestCase):
    def git(self, root, *args):
        return subprocess.run(
            ["git", "-C", str(root), *args],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )

    def test_diff_includes_edits_deletions_renames_and_untracked(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.git(root, "init", "-q")
            self.git(root, "config", "user.name", "RAECS Test")
            self.git(root, "config", "user.email", "raecs-test@example.invalid")

            (root / "scripts").mkdir()
            (root / "docs").mkdir()
            (root / "scripts/keep.py").write_text("before\\n", encoding="utf-8")
            (root / "docs/old.md").write_text("move me\\n", encoding="utf-8")
            (root / "docs/remove.md").write_text("delete me\\n", encoding="utf-8")
            self.git(root, "add", ".")
            self.git(root, "commit", "-qm", "baseline")
            base = self.git(root, "rev-parse", "HEAD").stdout.decode().strip()

            (root / "scripts/keep.py").write_text("after\\n", encoding="utf-8")
            (root / "docs/remove.md").unlink()
            self.git(root, "mv", "docs/old.md", "src-new.md")
            (root / "new-untracked.txt").write_text("untracked\\n", encoding="utf-8")

            changed = collect_changed_paths(root, base)
            self.assertEqual(
                changed,
                {
                    "scripts/keep.py",
                    "docs/old.md",
                    "docs/remove.md",
                    "src-new.md",
                    "new-untracked.txt",
                },
            )



class RafeeqPullRequestRegressionTests(unittest.TestCase):
    def test_pr29_project_allowlist_rejects_only_paths_outside_manifest(self):
        # Snapshot of Ar-Rafeeq 4's project-level RAECS_INTENT.yaml at review time.
        # This test deliberately checks the project allowlist, not the narrower
        # per-task file contract recorded in TASK_LEDGER.md.
        app_rules = validate_allowed_paths([
            "app.js", "prayer.js", "prayer-engine.js", "router.js",
            "pages/", "js/", "assets/", "styles.css", "variables.css",
            "manifest.json", "sw.js", "native-bridge.js",
            "capacitor.config.json", "android/", "README.md",
            "ARCHITECTURE.md", "REQUIREMENTS.md", "CHANGELOG.md",
            "RUNBOOK.md", "RAFEEQ_CONSTITUTION.md", "RAECS_POLICY.yaml",
            "RAECS_INTENT.yaml", "PROJECT_STATE.md", "TASK_LEDGER.md",
            "EVALS/", "DECISIONS/", "OPLOG/", "scripts/",
            "RAECS_EXECUTABLES_ALLOWLIST.txt", "RAECS_ROLES.yaml",
        ])
        pr29_paths = [
            ".github/workflows/android-apk-build.yml",
            "CHANGELOG.md", "OPLOG/2026-12-23-ui.log",
            "PROJECT_STATE.md", "TASK_LEDGER.md", "index.html",
            "package-lock.json", "package.json", "pages/home.html",
            "scripts/android/RafeeqAdhanBootReceiver.java",
            "scripts/android/RafeeqAdhanPlugin.java",
            "scripts/android/RafeeqAdhanReceiver.java",
            "scripts/android/RafeeqAdhanService.java",
            "scripts/android/RafeeqAdhanStopReceiver.java",
            "scripts/install-android-adhan.mjs",
            "scripts/prepare-android-web.mjs", "styles.css", "sw.js",
        ]
        denied = {path for path in pr29_paths if not is_path_allowed(path, app_rules)}
        self.assertEqual(
            denied,
            {
                ".github/workflows/android-apk-build.yml",
                "index.html",
                "package-lock.json",
                "package.json",
            },
        )
        # Broad scripts/ is explicitly allowed by the project manifest, so
        # the project-level checker must not falsely claim these are denied.
        self.assertTrue(
            is_path_allowed("scripts/android/RafeeqAdhanService.java", app_rules)
        )



class ScopeCheckCliTests(unittest.TestCase):
    def make_repo(self, root):
        script_source = Path(__file__).resolve().parents[1] / "scope_check.py"
        (root / "scripts").mkdir()
        (root / "src").mkdir()
        (root / "scripts/scope_check.py").write_text(
            script_source.read_text(encoding="utf-8"), encoding="utf-8"
        )
        (root / "RAECS_INTENT.yaml").write_text(
            'allowed_paths:\n  - "src/"\n', encoding="utf-8"
        )
        (root / "src/app.py").write_text("baseline\n", encoding="utf-8")
        self.git(root, "init", "-q")
        self.git(root, "config", "user.name", "RAECS Test")
        self.git(root, "config", "user.email", "raecs-test@example.invalid")
        self.git(root, "add", ".")
        self.git(root, "commit", "-qm", "baseline")
        return self.git(root, "rev-parse", "HEAD").stdout.decode().strip()

    def git(self, root, *args):
        return subprocess.run(
            ["git", "-C", str(root), *args],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )

    def run_scope_check(self, root, base):
        import os
        import sys

        env = os.environ.copy()
        env["RAECS_BASE_SHA"] = base
        env.pop("GITHUB_EVENT_PATH", None)
        return subprocess.run(
            [sys.executable, "scripts/scope_check.py"],
            cwd=root,
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )

    def test_cli_passes_for_allowed_changed_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = self.make_repo(root)
            (root / "src/app.py").write_text("changed\n", encoding="utf-8")
            result = self.run_scope_check(root, base)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("Result: PASS", result.stdout)

    def test_cli_blocks_unlisted_untracked_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = self.make_repo(root)
            (root / "outside.txt").write_text("not allowed\n", encoding="utf-8")
            result = self.run_scope_check(root, base)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("outside.txt", result.stdout)
            self.assertIn("Result: FAIL", result.stdout)

    def make_repo_with_required_license(self, root):
        script_source = Path(__file__).resolve().parents[1] / "scope_check.py"
        (root / "scripts").mkdir()
        (root / "src").mkdir()
        (root / "scripts/scope_check.py").write_text(
            script_source.read_text(encoding="utf-8"), encoding="utf-8"
        )
        (root / "RAECS_INTENT.yaml").write_text(
            'allowed_paths:\n  - "src/"\n  - "LICENSE"\n'
            'required_present_paths:\n  - "LICENSE"\n',
            encoding="utf-8",
        )
        (root / "src/app.py").write_text("baseline\n", encoding="utf-8")
        (root / "LICENSE").write_text("fixture license\n", encoding="utf-8")
        self.git(root, "init", "-q")
        self.git(root, "config", "user.name", "RAECS Test")
        self.git(root, "config", "user.email", "raecs-test@example.invalid")
        self.git(root, "add", ".")
        self.git(root, "commit", "-qm", "baseline")
        return self.git(root, "rev-parse", "HEAD").stdout.decode().strip()

    def test_cli_blocks_deleted_required_path(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = self.make_repo_with_required_license(root)
            (root / "LICENSE").unlink()
            result = self.run_scope_check(root, base)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("required paths missing", result.stdout)
            self.assertIn("LICENSE", result.stdout)
            self.assertIn("Result: FAIL", result.stdout)

    def test_cli_fails_closed_for_invalid_base_sha(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repo(root)
            result = self.run_scope_check(root, "not-a-commit-sha")
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn("FAIL CLOSED", result.stdout)


if __name__ == "__main__":
    unittest.main()
