"""Regression tests for project and immutable task scope enforcement."""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scope_check import (
    ScopeCheckError,
    collect_changed_paths,
    determine_task_id,
    is_path_allowed,
    load_rules,
    load_task_scope,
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
            (root / "scripts/keep.py").write_text("before\n", encoding="utf-8")
            (root / "docs/old.md").write_text("move me\n", encoding="utf-8")
            (root / "docs/remove.md").write_text("delete me\n", encoding="utf-8")
            self.git(root, "add", ".")
            self.git(root, "commit", "-qm", "baseline")
            base = self.git(root, "rev-parse", "HEAD").stdout.decode().strip()
            (root / "scripts/keep.py").write_text("after\n", encoding="utf-8")
            (root / "docs/remove.md").unlink()
            self.git(root, "mv", "docs/old.md", "src-new.md")
            (root / "new-untracked.txt").write_text("untracked\n", encoding="utf-8")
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
        # Snapshot of Ar-Rafeeq 4's project-level manifest at review time.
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
        self.assertTrue(
            is_path_allowed("scripts/android/RafeeqAdhanService.java", app_rules)
        )


class ImmutableProjectIntentTests(unittest.TestCase):
    def test_project_allowlist_is_loaded_from_base_not_worktree(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "RAECS_INTENT.yaml").write_text(
                'allowed_paths:\n  - "src/"\n', encoding="utf-8"
            )
            subprocess.run(["git", "-C", str(root), "init", "-q"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "RAECS Test"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "raecs-test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "add", "."], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-qm", "intent baseline"], check=True)
            base = subprocess.run(
                ["git", "-C", str(root), "rev-parse", "HEAD"],
                check=True, stdout=subprocess.PIPE, text=True
            ).stdout.strip()
            (root / "RAECS_INTENT.yaml").write_text(
                'allowed_paths:\n  - "/"\n', encoding="utf-8"
            )
            rules = load_rules(root, base)
            self.assertTrue(is_path_allowed("src/app.py", rules))
            self.assertFalse(is_path_allowed("outside.py", rules))


class TaskScopeAuthorizationTests(unittest.TestCase):
    def make_base(self, root):
        (root / "EVALS/TASK_SCOPES").mkdir(parents=True)
        (root / "EVALS/TASK_SCOPES/RAECS-TEST.yaml").write_text(
            'version: "1"\ntask_id: "RAECS-TEST"\nstatus: "approved"\n'
            'purpose: "test"\nallowed_paths:\n  - "src/"\n'
            'acceptance_criteria:\n  - "test"\n',
            encoding="utf-8",
        )
        (root / "TASK_LEDGER.md").write_text(
            "| Task ID | Description | Status | Owner | Evidence |\n"
            "| RAECS-TEST | test | IN_PROGRESS | test | test |\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "-C", str(root), "init", "-q"], check=True)
        subprocess.run(["git", "-C", str(root), "config", "user.name", "RAECS Test"], check=True)
        subprocess.run(["git", "-C", str(root), "config", "user.email", "raecs-test@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(root), "add", "."], check=True)
        subprocess.run(["git", "-C", str(root), "commit", "-qm", "authorized task base"], check=True)
        return subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            check=True, stdout=subprocess.PIPE, text=True
        ).stdout.strip()

    def test_loads_approved_contract_from_base_not_worktree(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = self.make_base(root)
            (root / "EVALS/TASK_SCOPES/RAECS-TEST.yaml").write_text(
                'version: "1"\ntask_id: "RAECS-TEST"\nstatus: "revoked"\n',
                encoding="utf-8",
            )
            rules = load_task_scope(root, base, "RAECS-TEST")
            self.assertTrue(is_path_allowed("src/app.py", rules))
            self.assertFalse(is_path_allowed("outside.py", rules))

    def test_missing_contract_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = self.make_base(root)
            with self.assertRaisesRegex(ScopeCheckError, "absent from the immutable task base"):
                load_task_scope(root, base, "RAECS-MISSING")

    def test_ledger_task_must_be_in_progress(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_base(root)
            (root / "TASK_LEDGER.md").write_text(
                "| Task ID | Description | Status | Owner | Evidence |\n"
                "| RAECS-TEST | test | DONE | test | test |\n",
                encoding="utf-8",
            )
            subprocess.run(["git", "-C", str(root), "add", "TASK_LEDGER.md"], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-qm", "close task"], check=True)
            current = subprocess.run(
                ["git", "-C", str(root), "rev-parse", "HEAD"],
                check=True, stdout=subprocess.PIPE, text=True
            ).stdout.strip()
            with self.assertRaisesRegex(ScopeCheckError, "must be IN_PROGRESS"):
                load_task_scope(root, current, "RAECS-TEST")

    def test_push_commit_message_can_supply_task_marker(self):
        with tempfile.TemporaryDirectory() as temp:
            event = Path(temp) / "event.json"
            event.write_text(
                '{"head_commit":{"message":"[RAECS-TASK-ID: RAECS-TEST] Enforce scope"}}',
                encoding="utf-8",
            )
            old_event = os.environ.get("GITHUB_EVENT_PATH")
            old_task = os.environ.pop("RAECS_TASK_ID", None)
            os.environ["GITHUB_EVENT_PATH"] = str(event)
            try:
                task_id, source = determine_task_id(Path(temp))
                self.assertEqual(task_id, "RAECS-TEST")
                self.assertEqual(source, "GitHub push.head_commit.message")
            finally:
                if old_event is None:
                    os.environ.pop("GITHUB_EVENT_PATH", None)
                else:
                    os.environ["GITHUB_EVENT_PATH"] = old_event
                if old_task is not None:
                    os.environ["RAECS_TASK_ID"] = old_task

    def test_pr_body_requires_exactly_one_task_marker(self):
        with tempfile.TemporaryDirectory() as temp:
            event = Path(temp) / "event.json"
            event.write_text(
                '{"pull_request":{"body":"review\n[RAECS-TASK-ID: RAECS-TEST]\n"}}',
                encoding="utf-8",
            )
            old_event = os.environ.get("GITHUB_EVENT_PATH")
            old_task = os.environ.pop("RAECS_TASK_ID", None)
            os.environ["GITHUB_EVENT_PATH"] = str(event)
            try:
                task_id, source = determine_task_id(Path(temp))
                self.assertEqual(task_id, "RAECS-TEST")
                self.assertEqual(source, "GitHub pull_request.body")
                event.write_text('{"pull_request":{"body":"no marker"}}', encoding="utf-8")
                with self.assertRaisesRegex(ScopeCheckError, "exactly one task marker"):
                    determine_task_id(Path(temp))
            finally:
                if old_event is None:
                    os.environ.pop("GITHUB_EVENT_PATH", None)
                else:
                    os.environ["GITHUB_EVENT_PATH"] = old_event
                if old_task is not None:
                    os.environ["RAECS_TASK_ID"] = old_task


class ScopeCheckCliTests(unittest.TestCase):
    def make_repo(self, root):
        script_source = Path(__file__).resolve().parents[1] / "scope_check.py"
        (root / "scripts").mkdir()
        (root / "src").mkdir()
        (root / "EVALS/TASK_SCOPES").mkdir(parents=True)
        (root / "scripts/scope_check.py").write_text(
            script_source.read_text(encoding="utf-8"), encoding="utf-8"
        )
        (root / "RAECS_INTENT.yaml").write_text(
            'allowed_paths:\n  - "src/"\n', encoding="utf-8"
        )
        (root / "EVALS/TASK_SCOPES/RAECS-TEST.yaml").write_text(
            'version: "1"\ntask_id: "RAECS-TEST"\nstatus: "approved"\n'
            'purpose: "CLI regression"\nallowed_paths:\n  - "src/"\n'
            'acceptance_criteria:\n  - "CLI test passes"\n',
            encoding="utf-8",
        )
        (root / "TASK_LEDGER.md").write_text(
            "| Task ID | Description | Status | Owner | Evidence |\n"
            "| RAECS-TEST | CLI regression | IN_PROGRESS | test | fixture |\n",
            encoding="utf-8",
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
        env = os.environ.copy()
        env["RAECS_BASE_SHA"] = base
        env["RAECS_TASK_ID"] = "RAECS-TEST"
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

    def test_cli_fails_closed_for_invalid_base_sha(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.make_repo(root)
            result = self.run_scope_check(root, "not-a-commit-sha")
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn("FAIL CLOSED", result.stdout)


if __name__ == "__main__":
    unittest.main()
