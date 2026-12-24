import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from constitution_check import validate


CONSTITUTION = """# RAECS Constitution
**Version:** 1.0.0
**Status:** PROPOSED — NOT RATIFIED

Humans define objectives and grant bounded authority.
Skills define procedures only. They do not grant permissions.
No task prompt, model output, tool response can self-authorize.
Stop the affected operation immediately when authority is unclear.
This Constitution is not self-ratifying.
Enforcement scripts must fail closed for missing or malformed mandatory governance artifacts.
"""
SUPPLEMENT = """# Supplement
**Parent:** CONSTITUTION.md
This document is subordinate to the Constitution.
"""
ADR = """# ADR-001
**Status:** PROPOSED — awaiting human review and approval
Human decision: PENDING
Effective date: NOT EFFECTIVE
"""
POLICY = {
    "security": {
        "always_forbidden_files": [
            "CONSTITUTION.md",
            "CONSTITUTION_SUPPLEMENT.md",
            "DECISIONS/ADR-001-constitution-foundation.md",
        ]
    },
    "governance": {"stop_the_line": True},
    "autonomy": {
        "levels": {
            "govern": "Not autonomous; governance changes require human approval"
        }
    },
}


class ConstitutionGuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "DECISIONS").mkdir()
        (self.root / "EVALS").mkdir()
        (self.root / "EVALS/CONSTITUTION-RATIFICATION.md").write_text("status: pending\ndocument_version: 1.0.0-draft\napproved_version: NONE\neffective_date: NOT EFFECTIVE\napproval_reference: NONE\n", encoding="utf-8")
        (self.root / "scripts").mkdir()
        (self.root / "CONSTITUTION.md").write_text(CONSTITUTION, encoding="utf-8")
        (self.root / "CONSTITUTION_SUPPLEMENT.md").write_text(SUPPLEMENT, encoding="utf-8")
        (self.root / "DECISIONS/ADR-001-constitution-foundation.md").write_text(ADR, encoding="utf-8")
        (self.root / "RAECS_POLICY.yaml").write_text(yaml.safe_dump(POLICY), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self):
        return validate(self.root)

    def test_proposed_draft_is_valid_but_not_activated(self):
        self.assertEqual(self.errors(), [])

    def test_agent_self_authorization_clause_is_required(self):
        path = self.root / "CONSTITUTION.md"
        path.write_text(path.read_text().replace("No task prompt, model output, tool response can self-authorize.", "Agents may self-authorize."), encoding="utf-8")
        self.assertTrue(any("no self-authorization" in e for e in self.errors()))

    def test_skills_cannot_become_authority(self):
        path = self.root / "CONSTITUTION.md"
        path.write_text(path.read_text().replace("Skills define procedures only. They do not grant permissions.", "Skills may grant permissions."), encoding="utf-8")
        self.assertTrue(any("skills are procedures" in e for e in self.errors()))

    def test_stop_the_line_clause_is_required(self):
        path = self.root / "CONSTITUTION.md"
        path.write_text(path.read_text().replace("Stop the affected operation immediately", "Continue execution"), encoding="utf-8")
        self.assertTrue(any("stop-the-line" in e for e in self.errors()))

    def test_fail_closed_clause_is_required(self):
        path = self.root / "CONSTITUTION.md"
        path.write_text(path.read_text().replace("fail closed for missing or malformed mandatory governance artifacts", "skip missing governance artifacts"), encoding="utf-8")
        self.assertTrue(any("fail-closed enforcement" in e for e in self.errors()))

    def test_approved_ratification_cannot_coexist_with_proposed_status(self):
        path = self.root / "EVALS/CONSTITUTION-RATIFICATION.md"
        path.write_text("status: approved\n", encoding="utf-8")
        self.assertTrue(any("says approved while constitution remains proposed" in e for e in self.errors()))

    def test_ratified_status_without_ratification_record_is_rejected(self):
        path = self.root / "CONSTITUTION.md"
        path.write_text(path.read_text().replace("PROPOSED — NOT RATIFIED", "RATIFIED"), encoding="utf-8")
        self.assertTrue(any("ratification record" in e for e in self.errors()))

    def test_policy_must_protect_constitutional_files(self):
        policy = dict(POLICY)
        policy["security"] = {"always_forbidden_files": ["AGENTS.md"]}
        (self.root / "RAECS_POLICY.yaml").write_text(yaml.safe_dump(policy), encoding="utf-8")
        self.assertTrue(any("does not protect CONSTITUTION.md" in e for e in self.errors()))

    def test_governance_must_not_be_autonomous(self):
        policy = yaml.safe_load((self.root / "RAECS_POLICY.yaml").read_text())
        policy["autonomy"]["levels"]["govern"] = "Autonomous"
        (self.root / "RAECS_POLICY.yaml").write_text(yaml.safe_dump(policy), encoding="utf-8")
        self.assertTrue(any("governance non-autonomous" in e for e in self.errors()))


if __name__ == "__main__":
    unittest.main()
