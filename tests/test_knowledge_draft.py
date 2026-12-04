# SPDX-License-Identifier: AGPL-3.0-only
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("draft_checker", ROOT / "tools/check_knowledge_draft.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class DraftChecks(unittest.TestCase):
    def test_actual_synthetic_drafts_are_not_certified_by_shape_pass(self):
        for name in ("KC-SYN-HANDOFF-001.md", "PROC-SYN-DOC-CHECK-001.md"):
            with self.subTest(name=name):
                result = checker.check(ROOT / "examples" / name)
                self.assertEqual(result["status"], "PASS", result)
                self.assertFalse(result["approval_proven"])
                self.assertFalse(result["semantic_fidelity_verified"])

    def altered(self, old, new):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.md"
            text = (ROOT / "examples/KC-SYN-HANDOFF-001.md").read_text(encoding="utf-8")
            self.assertIn(old, text)
            path.write_text(text.replace(old, new), encoding="utf-8")
            return checker.check(path)

    def test_review_status_cannot_replace_claim_basis(self):
        self.assertEqual(self.altered("basis: HYPOTHETICAL", "basis: EXPERT_REVIEWED")["status"], "FAIL")

    def test_malformed_status_type_is_rejected_without_a_crash(self):
        self.assertEqual(self.altered("basis: HYPOTHETICAL", "basis: [HYPOTHETICAL]")["status"], "FAIL")

    def test_approval_cannot_be_installed_by_draft_metadata(self):
        self.assertEqual(self.altered("operational_authority_status: ADVISORY_ONLY", "operational_authority_status: APPROVED_FOR_DEFINED_USE")["status"], "FAIL")

    def test_duplicate_status_is_not_silently_overwritten(self):
        with self.assertRaises(checker.yaml.YAMLError):
            self.altered("operational_authority_status: ADVISORY_ONLY", "operational_authority_status: APPROVED_FOR_DEFINED_USE\noperational_authority_status: ADVISORY_ONLY")

    def test_proc_identity_does_not_silently_reclassify_a_kc(self):
        self.assertEqual(self.altered("artifact_id: KC-SYN-HANDOFF-001", "artifact_id: PROC-SYN-HANDOFF-001")["status"], "FAIL")

    def test_unknown_fields_survive_read_only_check(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.md"
            text = (ROOT / "examples/KC-SYN-HANDOFF-001.md").read_text(encoding="utf-8")
            path.write_text(text.replace('version: "0.1"', 'version: "0.1"\ncustom_field: preserve-me'), encoding="utf-8")
            before = path.read_bytes()
            self.assertEqual(checker.check(path)["status"], "PASS")
            self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
