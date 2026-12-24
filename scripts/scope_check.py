#!/usr/bin/env python3
"""Fail-closed enforcement of RAECS_INTENT.yaml allowed_paths.

Allowed entries are exact file paths or directory prefixes ending in '/'.
No glob syntax is accepted. The check compares the task base with the current
working tree and also includes non-ignored untracked files.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable

EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
SHA_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")


class ScopeCheckError(RuntimeError):
    pass


def run_git(root: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and result.returncode:
        detail = result.stderr.decode("utf-8", "replace").strip()
        raise ScopeCheckError(f"git {' '.join(args)} failed: {detail}")
    return result


def valid_repo_path(value: str) -> bool:
    if (
        not value
        or value.startswith("/")
        or "\\" in value
        or "\x00" in value
        or any(ord(char) < 32 or ord(char) == 127 for char in value)
    ):
        return False
    parts = value.split("/")
    return all(part not in ("", ".", "..") for part in parts)


def validate_allowed_paths(raw: object) -> list[tuple[str, bool]]:
    if not isinstance(raw, list) or not raw:
        raise ScopeCheckError("allowed_paths must be a non-empty list")
    rules: list[tuple[str, bool]] = []
    seen: set[str] = set()
    for item in raw:
        if not isinstance(item, str) or not item:
            raise ScopeCheckError("each allowed_paths entry must be a non-empty string")
        directory = item.endswith("/")
        path = item[:-1] if directory else item
        if not valid_repo_path(path):
            raise ScopeCheckError(f"invalid allowed_paths entry: {item!r}")
        if any(char in path for char in "*?[]"):
            raise ScopeCheckError(f"wildcards are not supported in allowed_paths: {item!r}")
        canonical = path + ("/" if directory else "")
        if canonical in seen:
            raise ScopeCheckError(f"duplicate allowed_paths entry: {item!r}")
        seen.add(canonical)
        rules.append((path, directory))
    return rules


def is_path_allowed(path: str, rules: Iterable[tuple[str, bool]]) -> bool:
    if not valid_repo_path(path):
        return False
    for rule, is_directory in rules:
        if path == rule or (is_directory and path.startswith(rule + "/")):
            return True
    return False


def determine_base_sha(root: Path) -> tuple[str, str]:
    override = os.environ.get("RAECS_BASE_SHA", "").strip()
    if override:
        if set(override) == {"0"}:
            return EMPTY_TREE, "RAECS_BASE_SHA (initial commit)"
        if not SHA_RE.fullmatch(override):
            raise ScopeCheckError("RAECS_BASE_SHA must be a full 40- or 64-character commit SHA")
        return override, "RAECS_BASE_SHA"

    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if event_path:
        try:
            event = json.loads(Path(event_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ScopeCheckError(f"cannot read GitHub event payload: {exc}") from exc
        if not isinstance(event, dict):
            raise ScopeCheckError("GitHub event payload must be a JSON object")
        if isinstance(event.get("pull_request"), dict):
            base = event["pull_request"].get("base", {}).get("sha", "")
            source = "GitHub pull_request.base.sha"
        elif "before" in event:
            base = event.get("before", "")
            source = "GitHub push.before"
        else:
            raise ScopeCheckError("GitHub event has no supported pull_request.base.sha or push.before")
        if not isinstance(base, str):
            raise ScopeCheckError("GitHub event base SHA is malformed")
        if set(base) == {"0"}:
            return EMPTY_TREE, source + " (initial commit)"
        if not SHA_RE.fullmatch(base):
            raise ScopeCheckError("GitHub event base SHA is malformed")
        return base, source

    upstream = run_git(
        root, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}", check=False
    )
    if upstream.returncode == 0:
        upstream_ref = upstream.stdout.decode().strip()
        merge_base = run_git(root, "merge-base", "HEAD", upstream_ref, check=False)
        if merge_base.returncode == 0:
            return merge_base.stdout.decode().strip(), f"local merge-base with {upstream_ref}"
        raise ScopeCheckError("cannot determine merge-base with the configured upstream")
    parent = run_git(root, "rev-parse", "--verify", "HEAD^", check=False)
    if parent.returncode != 0:
        return EMPTY_TREE, "local initial-commit fallback"
    raise ScopeCheckError(
        "no GitHub event base or configured upstream; set RAECS_BASE_SHA to the task's full base commit. "
        "HEAD^ is intentionally not used because it can miss earlier commits in a multi-commit task."
    )


def ensure_base_available(root: Path, base_sha: str) -> None:
    if base_sha == EMPTY_TREE:
        return
    probe = run_git(root, "cat-file", "-e", base_sha + "^{commit}", check=False)
    if probe.returncode == 0:
        return
    remotes = run_git(root, "remote", check=False).stdout.decode().splitlines()
    if "origin" not in remotes:
        raise ScopeCheckError("base commit is unavailable locally and no origin remote exists")
    fetched = run_git(root, "fetch", "--no-tags", "--depth=1", "origin", base_sha, check=False)
    if fetched.returncode:
        detail = fetched.stderr.decode("utf-8", "replace").strip()
        raise ScopeCheckError(f"cannot fetch required base commit; refusing to guess: {detail}")
    probe = run_git(root, "cat-file", "-e", base_sha + "^{commit}", check=False)
    if probe.returncode:
        raise ScopeCheckError("base commit remains unavailable after fetch")


def collect_changed_paths(root: Path, base_sha: str) -> set[str]:
    tracked = run_git(root, "diff", "--name-only", "-z", "--no-renames", base_sha, "--")
    untracked = run_git(root, "ls-files", "--others", "--exclude-standard", "-z")
    paths = set()
    for raw in tracked.stdout.split(b"\x00") + untracked.stdout.split(b"\x00"):
        if raw:
            paths.add(os.fsdecode(raw))
    return paths


def load_rules(root: Path, base_sha: str) -> list[tuple[str, bool]]:
    if base_sha == EMPTY_TREE:
        raise ScopeCheckError("project intent scope cannot be loaded from an empty-tree base")
    manifest = run_git(root, "show", f"{base_sha}:RAECS_INTENT.yaml", check=False)
    if manifest.returncode:
        raise ScopeCheckError("RAECS_INTENT.yaml is absent from the immutable task base")
    try:
        import yaml
    except ImportError as exc:
        raise ScopeCheckError("PyYAML is required: python3 -m pip install pyyaml") from exc
    try:
        data = yaml.safe_load(manifest.stdout.decode("utf-8"))
    except Exception as exc:
        raise ScopeCheckError(f"cannot parse RAECS_INTENT.yaml from task base: {exc}") from exc
    if not isinstance(data, dict):
        raise ScopeCheckError("RAECS_INTENT.yaml in task base must contain a YAML mapping")
    return validate_allowed_paths(data.get("allowed_paths"))



def determine_task_id(root: Path) -> tuple[str, str]:
    task_id = os.environ.get("RAECS_TASK_ID", "").strip()
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    event_task_id = ""
    event_source = ""
    if event_path:
        try:
            event = json.loads(Path(event_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ScopeCheckError(f"cannot read GitHub event payload for task ID: {exc}") from exc
        if not isinstance(event, dict):
            raise ScopeCheckError("GitHub event payload must be a JSON object")
        pull_request = event.get("pull_request")
        if isinstance(pull_request, dict):
            body = pull_request.get("body") or ""
            if not isinstance(body, str):
                raise ScopeCheckError("pull request body is malformed")
            marker_source = body
            event_source = "GitHub pull_request.body"
        else:
            head_commit = event.get("head_commit")
            if isinstance(head_commit, dict):
                message = head_commit.get("message") or ""
                if not isinstance(message, str):
                    raise ScopeCheckError("push head_commit message is malformed")
                marker_source = message
                event_source = "GitHub push.head_commit.message"
            else:
                marker_source = ""
        if marker_source:
            matches = re.findall(r"(?m)^\s*\[RAECS-TASK-ID:\s*(RAECS-[A-Z0-9]+)\s*\](?:\s+.*)?$", marker_source)
            if len(matches) != 1:
                raise ScopeCheckError(
                    "GitHub event must contain exactly one task marker: [RAECS-TASK-ID: RAECS-XXX]"
                )
            event_task_id = matches[0]
    if task_id and event_task_id and task_id != event_task_id:
        raise ScopeCheckError("RAECS_TASK_ID conflicts with the GitHub event task marker")
    selected = task_id or event_task_id
    if not re.fullmatch(r"RAECS-[A-Z0-9]+", selected):
        raise ScopeCheckError(
            "task ID is required; set RAECS_TASK_ID locally or add [RAECS-TASK-ID: RAECS-XXX] "
            "to the pull request body or squash-merge commit title"
        )
    return selected, "RAECS_TASK_ID" if task_id else event_source



def load_task_scope(root: Path, base_sha: str, task_id: str) -> list[tuple[str, bool]]:
    if base_sha == EMPTY_TREE:
        raise ScopeCheckError("task scope cannot be loaded from an empty-tree base")
    contract_path = f"EVALS/TASK_SCOPES/{task_id}.yaml"
    contract_result = run_git(root, "show", f"{base_sha}:{contract_path}", check=False)
    if contract_result.returncode:
        raise ScopeCheckError(
            f"approved task contract {contract_path} is absent from the immutable task base"
        )
    ledger_result = run_git(root, "show", f"{base_sha}:TASK_LEDGER.md", check=False)
    if ledger_result.returncode:
        raise ScopeCheckError("TASK_LEDGER.md is absent from the immutable task base")

    try:
        import yaml
    except ImportError as exc:
        raise ScopeCheckError("PyYAML is required: python3 -m pip install pyyaml") from exc
    try:
        contract = yaml.safe_load(contract_result.stdout.decode("utf-8"))
    except Exception as exc:
        raise ScopeCheckError(f"cannot parse {contract_path} from task base: {exc}") from exc
    if not isinstance(contract, dict):
        raise ScopeCheckError(f"{contract_path} must contain a YAML mapping")
    if contract.get("version") != "1":
        raise ScopeCheckError(f"{contract_path} has an unsupported version")
    if contract.get("task_id") != task_id:
        raise ScopeCheckError(f"{contract_path} task_id does not match the requested task")
    if contract.get("status") != "approved":
        raise ScopeCheckError(f"{contract_path} is not explicitly approved")
    if not isinstance(contract.get("purpose"), str) or not contract["purpose"].strip():
        raise ScopeCheckError(f"{contract_path} purpose is missing")
    criteria = contract.get("acceptance_criteria")
    if not isinstance(criteria, list) or not criteria or not all(
        isinstance(item, str) and item.strip() for item in criteria
    ):
        raise ScopeCheckError(f"{contract_path} acceptance_criteria must be a non-empty string list")

    ledger_text = ledger_result.stdout.decode("utf-8", "replace")
    ledger_rows = []
    for line in ledger_text.splitlines():
        if line.startswith("|"):
            columns = [column.strip() for column in line.strip().strip("|").split("|")]
            if columns and columns[0] == task_id:
                ledger_rows.append(columns)
    if len(ledger_rows) != 1 or len(ledger_rows[0]) < 5:
        raise ScopeCheckError(f"{task_id} must have exactly one valid row in TASK_LEDGER.md at task base")
    if ledger_rows[0][2] != "IN_PROGRESS":
        raise ScopeCheckError(f"{task_id} must be IN_PROGRESS in TASK_LEDGER.md at task base")
    return validate_allowed_paths(contract.get("allowed_paths"))


def main() -> int:
    try:
        root_result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if root_result.returncode:
            raise ScopeCheckError("not inside a Git work tree")
        root = Path(root_result.stdout.decode().strip())
        base_sha, base_source = determine_base_sha(root)
        ensure_base_available(root, base_sha)
        project_rules = load_rules(root, base_sha)
        task_id, task_id_source = determine_task_id(root)
        task_rules = load_task_scope(root, base_sha, task_id)
        changed = sorted(collect_changed_paths(root, base_sha))

        denied_project = [path for path in changed if not is_path_allowed(path, project_rules)]
        denied_task = [path for path in changed if not is_path_allowed(path, task_rules)]
        print("RAECS PROJECT + TASK PATH SCOPE")
        print(f"Base source: {base_source}")
        print(f"Task ID: {task_id} ({task_id_source})")
        print(f"Changed paths: {len(changed)}")
        if denied_project or denied_task:
            if denied_project:
                print("BLOCKED — paths outside project allowed_paths:")
                for path in denied_project:
                    print(f"  ✗ {path}")
            if denied_task:
                print(f"BLOCKED — paths outside {task_id} task allowed_paths:")
                for path in denied_task:
                    print(f"  ✗ {path}")
            denied = sorted(set(denied_project) | set(denied_task))
            print(f"Result: FAIL ({len(denied)} unauthorized path(s))")
            return 1
        print("Result: PASS — every changed path is within project and task scope")
        return 0
    except ScopeCheckError as exc:
        print(f"RAECS SCOPE CHECK ERROR — FAIL CLOSED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
