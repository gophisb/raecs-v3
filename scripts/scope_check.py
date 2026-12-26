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


def validate_required_present_paths(raw: object) -> list[str]:
    """Validate the optional required_present_paths manifest field.

    Entries are exact file paths that must exist in the tree. Unlike
    allowed_paths, directory prefixes are not meaningful here: presence of a
    directory must not satisfy a required-file obligation.
    """
    if raw is None:
        return []
    if not isinstance(raw, list):
        raise ScopeCheckError("required_present_paths must be a list")
    seen: set[str] = set()
    required: list[str] = []
    for item in raw:
        if not isinstance(item, str) or not item:
            raise ScopeCheckError("each required_present_paths entry must be a non-empty string")
        if item.endswith("/"):
            raise ScopeCheckError(f"required_present_paths entries must be files, not directories: {item!r}")
        if not valid_repo_path(item):
            raise ScopeCheckError(f"invalid required_present_paths entry: {item!r}")
        if any(char in item for char in "*?[]"):
            raise ScopeCheckError(f"wildcards are not supported in required_present_paths: {item!r}")
        if item in seen:
            raise ScopeCheckError(f"duplicate required_present_paths entry: {item!r}")
        seen.add(item)
        required.append(item)
    return required


def find_missing_required_paths(root: Path, required: Iterable[str]) -> list[str]:
    return [path for path in required if not (root / path).is_file()]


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


def load_manifest(root: Path) -> tuple[list[tuple[str, bool]], list[str]]:
    try:
        import yaml
    except ImportError as exc:
        raise ScopeCheckError("PyYAML is required: python3 -m pip install pyyaml") from exc
    manifest = root / "RAECS_INTENT.yaml"
    if not manifest.is_file():
        raise ScopeCheckError("RAECS_INTENT.yaml is missing; scope cannot be established")
    try:
        data = yaml.safe_load(manifest.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ScopeCheckError(f"cannot parse RAECS_INTENT.yaml: {exc}") from exc
    if not isinstance(data, dict):
        raise ScopeCheckError("RAECS_INTENT.yaml must contain a YAML mapping")
    return (
        validate_allowed_paths(data.get("allowed_paths")),
        validate_required_present_paths(data.get("required_present_paths")),
    )


def load_rules(root: Path) -> list[tuple[str, bool]]:
    rules, _required = load_manifest(root)
    return rules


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
        rules, required_present = load_manifest(root)
        base_sha, base_source = determine_base_sha(root)
        ensure_base_available(root, base_sha)
        changed = sorted(collect_changed_paths(root, base_sha))

        denied = [path for path in changed if not is_path_allowed(path, rules)]
        missing_required = find_missing_required_paths(root, required_present)
        print("RAECS INTENT PATH SCOPE")
        print(f"Base source: {base_source}")
        print(f"Changed paths: {len(changed)}")
        if missing_required:
            print("BLOCKED — required paths missing:")
            for path in missing_required:
                print(f"  ✗ {path}")
        if denied:
            print("BLOCKED — paths outside allowed_paths:")
            for path in denied:
                print(f"  ✗ {path}")
        if missing_required or denied:
            print(
                f"Result: FAIL ({len(missing_required)} missing required path(s), "
                f"{len(denied)} unauthorized path(s))"
            )
            return 1
        print("Result: PASS — every changed path is within allowed_paths")
        return 0
    except ScopeCheckError as exc:
        print(f"RAECS SCOPE CHECK ERROR — FAIL CLOSED: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
