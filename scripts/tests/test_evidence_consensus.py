"""Tests for the restored evidence-chain and triple-consensus gates.

evidence-chain.sh must be tamper-evident: linkage breaks and removed
entries fail verification, and verification is fail-closed — a missing or
stale chain is a failure, not a warning. consensus-gate.sh
must pass only when all three independent controls pass.
"""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from _fixtures import combined, make_clean_repo, run_gate


class EvidenceChainTests(unittest.TestCase):
    def fixture(self) -> Path:
        holder = Path(tempfile.mkdtemp(prefix="raecs-chain-"))
        self.addCleanup(shutil.rmtree, holder, ignore_errors=True)
        return make_clean_repo(dest=holder / "repo")

    def test_verify_reports_not_initialized_without_chain(self) -> None:
        repo = self.fixture()
        result = run_gate(repo, "evidence-chain.sh", "verify")
        # Fail closed: an absent chain must never look like a passing check.
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("not initialized", combined(result))

    def test_record_then_verify_is_fresh_and_valid(self) -> None:
        repo = self.fixture()
        recorded = run_gate(repo, "evidence-chain.sh", "record")
        self.assertEqual(recorded.returncode, 0, combined(recorded))
        verified = run_gate(repo, "evidence-chain.sh", "verify")
        self.assertEqual(verified.returncode, 0, combined(verified))
        self.assertIn("valid", combined(verified))
        self.assertIn("current", combined(verified))

    def test_verify_detects_tampered_entry(self) -> None:
        repo = self.fixture()
        run_gate(repo, "evidence-chain.sh", "record")
        chain = repo / "EVALS" / "EVIDENCE_CHAIN.sha256"
        lines = chain.read_text(encoding="utf-8").splitlines()
        entry, snap = lines[0].split()
        # Flip one hex digit of the entry hash: linkage must break.
        flipped = ("0" if entry[0] != "0" else "1") + entry[1:]
        lines[0] = f"{flipped} {snap}"
        chain.write_text("\n".join(lines) + "\n", encoding="utf-8")
        result = run_gate(repo, "evidence-chain.sh", "verify")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("tamper", combined(result))

    def test_verify_detects_removed_entry(self) -> None:
        repo = self.fixture()
        run_gate(repo, "evidence-chain.sh", "record")
        run_gate(repo, "evidence-chain.sh", "record")
        chain = repo / "EVALS" / "EVIDENCE_CHAIN.sha256"
        lines = chain.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 2)
        chain.write_text(lines[1] + "\n", encoding="utf-8")
        result = run_gate(repo, "evidence-chain.sh", "verify")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("tamper", combined(result))

    def test_verify_detects_malformed_chain(self) -> None:
        repo = self.fixture()
        chain = repo / "EVALS" / "EVIDENCE_CHAIN.sha256"
        chain.parent.mkdir(parents=True, exist_ok=True)
        chain.write_text("not-a-hash-line\n", encoding="utf-8")
        result = run_gate(repo, "evidence-chain.sh", "verify")
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("malformed", combined(result))

    def test_verify_reports_stale_after_evidence_changes(self) -> None:
        repo = self.fixture()
        run_gate(repo, "evidence-chain.sh", "record")
        oplog = sorted((repo / "OPLOG").glob("*.log"))[0]
        with oplog.open("a", encoding="utf-8") as handle:
            handle.write("[2026-12-24T00:00:00Z] [STALE-TEST] [agent] [test] change\n")
        result = run_gate(repo, "evidence-chain.sh", "verify")
        # Fail closed: evidence changed since the last record must fail
        # verification until an operator records it explicitly.
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("stale", combined(result))

    def test_generated_objective_files_do_not_make_chain_stale(self) -> None:
        repo = self.fixture()
        run_gate(repo, "evidence-chain.sh", "record")
        generated = run_gate(repo, "objective-evidence.sh")
        self.assertEqual(generated.returncode, 0, combined(generated))
        verified = run_gate(repo, "evidence-chain.sh", "verify")
        self.assertEqual(verified.returncode, 0, combined(verified))
        self.assertIn("current", combined(verified))

    def test_verify_checks_external_expected_head(self) -> None:
        repo = self.fixture()
        run_gate(repo, "evidence-chain.sh", "record")
        chain = repo / "EVALS" / "EVIDENCE_CHAIN.sha256"
        head = chain.read_text(encoding="utf-8").splitlines()[-1].split()[0]
        matched = run_gate(
            repo,
            "evidence-chain.sh",
            "verify",
            extra_env={"RAECS_EVIDENCE_CHAIN_EXPECTED_HEAD": head},
        )
        self.assertEqual(matched.returncode, 0, combined(matched))
        mismatched = run_gate(
            repo,
            "evidence-chain.sh",
            "verify",
            extra_env={"RAECS_EVIDENCE_CHAIN_EXPECTED_HEAD": "0" * 64},
        )
        self.assertNotEqual(mismatched.returncode, 0, combined(mismatched))
        self.assertIn("head mismatch", combined(mismatched))


class ConsensusGateTests(unittest.TestCase):
    def fixture(self) -> Path:
        holder = Path(tempfile.mkdtemp(prefix="raecs-consensus-"))
        self.addCleanup(shutil.rmtree, holder, ignore_errors=True)
        return make_clean_repo(dest=holder / "repo")

    def test_consensus_passes_on_clean_tree(self) -> None:
        repo = self.fixture()
        result = run_gate(repo, "consensus-gate.sh", timeout=600)
        self.assertEqual(result.returncode, 0, combined(result))
        self.assertIn("triple consensus passed", combined(result))

    def test_consensus_fails_when_a_control_fails(self) -> None:
        repo = self.fixture()
        (repo / ".consensus-sneaky").write_text("hidden file breaks the scan\n", encoding="utf-8")
        result = run_gate(repo, "consensus-gate.sh", timeout=600)
        self.assertNotEqual(result.returncode, 0, combined(result))
        self.assertIn("consensus failed", combined(result))
        self.assertIn("SECURITY", combined(result))


if __name__ == "__main__":
    unittest.main()
