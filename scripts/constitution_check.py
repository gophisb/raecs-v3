#!/usr/bin/env python3
"""Validate RAECS constitutional artifacts without activating draft authority."""
from pathlib import Path
import re
import sys
import yaml


def _status(text: str, label: str) -> str:
    match = re.search(rf"^\*\*{re.escape(label)}:\*\*\s*(.+?)\s*$", text, re.M)
    return match.group(1).strip() if match else ""


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    constitution_path = root / "CONSTITUTION.md"
    supplement_path = root / "CONSTITUTION_SUPPLEMENT.md"
    adr_path = root / "DECISIONS/ADR-001-constitution-foundation.md"
    policy_path = root / "RAECS_POLICY.yaml"
    for path in (constitution_path, supplement_path, adr_path, policy_path):
        if not path.is_file():
            errors.append(f"required governance artifact missing: {path.relative_to(root)}")
    if errors:
        return errors

    constitution = constitution_path.read_text(encoding="utf-8")
    supplement = supplement_path.read_text(encoding="utf-8")
    adr = adr_path.read_text(encoding="utf-8")
    status = _status(constitution, "Status")
    version_match = re.search(r"^\*\*Version:\*\*\s*(\S+)", constitution, re.M)
    version = version_match.group(1) if version_match else ""
    if not version:
        errors.append("CONSTITUTION.md has no version")
    if status not in {"PROPOSED — NOT RATIFIED", "RATIFIED"}:
        errors.append("constitution status must be PROPOSED — NOT RATIFIED or RATIFIED")

    required_clauses = {
        "human authority": "Humans define objectives",
        "skills are procedures, not authority": "Skills define procedures only",
        "no self-authorization": "No task prompt, model output",
        "stop-the-line": "Stop the affected operation immediately",
        "draft is not self-ratifying": "This Constitution is not self-ratifying",
        "fail-closed enforcement": "fail closed for missing or malformed mandatory governance artifacts",
    }
    for label, phrase in required_clauses.items():
        if phrase.casefold() not in constitution.casefold():
            errors.append(f"constitution missing required safeguard: {label}")

    if "Parent:" not in supplement or "CONSTITUTION.md" not in supplement:
        errors.append("supplement must explicitly identify CONSTITUTION.md as its parent")
    if "subordinate to the Constitution" not in supplement:
        errors.append("supplement must declare itself subordinate to the Constitution")

    adr_status = _status(adr, "Status")
    ratification_path = root / "EVALS/CONSTITUTION-RATIFICATION.md"
    if not ratification_path.is_file():
        errors.append("EVALS/CONSTITUTION-RATIFICATION.md is required")
    if status == "PROPOSED — NOT RATIFIED":
        if "PENDING" not in adr or "NOT EFFECTIVE" not in adr:
            errors.append("proposed constitution requires pending ADR approval and NOT EFFECTIVE state")
        if ratification_path.is_file():
            ratification = ratification_path.read_text(encoding="utf-8")
            if any(line.strip().lower() == "status: approved" for line in ratification.splitlines()):
                errors.append("ratification record says approved while constitution remains proposed")
    elif status == "RATIFIED":
        if not ratification_path.is_file():
            errors.append("ratified constitution requires EVALS/CONSTITUTION-RATIFICATION.md")
        else:
            ratification = ratification_path.read_text(encoding="utf-8")
            fields = {
                "status": r"^status:\s*approved\s*$",
                "approved_version": rf'^approved_version:\s*["\']?{re.escape(version)}["\']?\s*$',
                "effective_date": r"^effective_date:\s*\d{4}-\d{2}-\d{2}\s*$",
                "approval_reference": r"^approval_reference:\s*\S.+$",
            }
            for field, pattern in fields.items():
                if not re.search(pattern, ratification, re.M | re.I):
                    errors.append(f"ratification record missing valid {field}")
        if adr_status.startswith("PROPOSED"):
            errors.append("ADR must be approved before constitution can be ratified")

    try:
        policy = yaml.safe_load(policy_path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return errors + [f"RAECS_POLICY.yaml parse error: {exc}"]
    if not isinstance(policy, dict):
        return errors + ["RAECS_POLICY.yaml root must be a mapping"]
    protected = policy.get("security", {}).get("always_forbidden_files", [])
    for path in ("CONSTITUTION.md", "CONSTITUTION_SUPPLEMENT.md", "DECISIONS/ADR-001-constitution-foundation.md"):
        if path not in protected:
            errors.append(f"policy does not protect {path}")
    if policy.get("governance", {}).get("stop_the_line") is not True:
        errors.append("policy governance.stop_the_line must be true")
    autonomy = policy.get("autonomy", {})
    if autonomy.get("levels", {}).get("govern") != "Not autonomous; governance changes require human approval":
        errors.append("policy must keep governance non-autonomous")
    return errors


if __name__ == "__main__":
    problems = validate(Path(__file__).resolve().parent.parent)
    if problems:
        for problem in problems:
            print(f"✗ CONSTITUTION: {problem}", file=sys.stderr)
        raise SystemExit(1)
    print("✓ constitutional artifacts structurally consistent")
