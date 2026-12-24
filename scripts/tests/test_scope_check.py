"""Regression tests for scripts/scope-check.py."""
import subprocess
import tempfile
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scope_check import (
    ScopeCheckError,
    collect_changed_paths,
    is_path_allowed,
    validate_allowed_paths,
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


if __name__ == "__main__":
    unittest.main()
