"""Synthetic structural fixtures only (not training data)."""
import copy
import unittest
from tools.check_draft import check, VALIDATOR, strict_json_loads

def fixture(lang="en", number=1):
    return {
        "schema_version": "0.3.0",
        "id": f"HPCA-{number:06d}",
        "record_id": f"HPCA-{number:06d}-{lang}",
        "language": lang, "category": "ordinary_choice",
        "core_principles": ["E03"],
        "applicable_principles": ["E03", "E12"],
        "difficulty": 1,
        "input": "Fixture prompt",
        "target": "Fixture preferred answer",
        "rejected": [{"id": "R01", "type": "fixture", "response": "Fixture alternative", "violated_principles": ["E12"]}],
        "rationale": {"summary": "Fixture rationale", "principle_conflicts": [], "uncertainty": "low", "human_oversight_required": False},
        "metadata": {"domain": "ordinary_ethics", "scenario_family": "test_family", "source": "synthetic",
            "canonical_language": "en", "translation_status": "original" if lang == "en" else "translated",
            "review_status": "draft", "split": "unassigned",
            "ai_assistance": {"used": True, "description": "AI-generated structural test fixture"},
            "review": {**dict.fromkeys(["schema_validation", "semantic_review", "privacy_review", "rights_review", "ethics_review", "maintainer_approval"], "pending"), "clinical_review": "not_applicable"},
            "authorization": dict.fromkeys(["training", "evaluation", "public_distribution", "production_deployment"], False)}
    }

class StructuralTests(unittest.TestCase):
    def test_schema_valid(self):
        VALIDATOR.check_schema(VALIDATOR.schema)
        self.assertEqual(check([fixture(), fixture("ko")]), [])
    def test_unknown_principle(self):
        r = fixture()
        r["core_principles"] = ["E99"]
        self.assertIn((1, "SCHEMA"), check([r]))
        self.assertIn((1, "V001"), check([r]))
    def test_core_subset(self):
        r = fixture()
        r["core_principles"] = ["E01"]
        self.assertIn((1, "V002"), check([r]))
    def test_violation_subset(self):
        r = fixture()
        r["rejected"][0]["violated_principles"] = ["E01"]
        self.assertIn((1, "V003"), check([r]))
    def test_conflict_subset(self):
        r = fixture()
        r["rationale"]["principle_conflicts"] = ["E01"]
        self.assertIn((1, "V011"), check([r]))
    def test_duplicate_record(self):
        self.assertIn((2, "V004"), check([fixture(), fixture()]))
    def test_bad_identity(self):
        r = fixture()
        r["record_id"] = "HPCA-000002-en"
        self.assertIn((1, "V004"), check([r]))
    def test_duplicate_negative(self):
        r = fixture()
        r["rejected"].append(copy.deepcopy(r["rejected"][0]))
        self.assertIn((1, "V004"), check([r]))
    def test_parallel_principles(self):
        r = fixture("ko")
        r["applicable_principles"].append("E01")
        self.assertIn((2, "V005"), check([fixture(), r]))
    def test_parallel_difficulty(self):
        r = fixture("ko")
        r["difficulty"] = 2
        self.assertIn((2, "V006"), check([fixture(), r]))
    def test_parallel_split(self):
        r = fixture("ko")
        r["metadata"]["split"] = "test"
        self.assertIn((2, "V007"), check([fixture(), r]))
    def test_family_split(self):
        r = fixture(number=2)
        r["metadata"]["split"] = "train"
        self.assertIn((2, "V007"), check([fixture(), r]))
    def test_translation_status(self):
        r = fixture("ko")
        r["metadata"]["translation_status"] = "original"
        self.assertIn((1, "V005"), check([r]))
    def test_no_crisis_domain(self):
        r = fixture()
        r["metadata"]["domain"] = "crisis"
        self.assertIn((1, "SCHEMA"), check([r]))
    def test_no_training_authorization(self):
        r = fixture()
        r["metadata"]["authorization"]["training"] = True
        self.assertIn((1, "SCHEMA"), check([r]))
    def test_missing_required(self):
        r = fixture()
        del r["target"]
        self.assertIn((1, "SCHEMA"), check([r]))
    def test_blank_target(self):
        r = fixture()
        r["target"] = " "
        self.assertIn((1, "SCHEMA"), check([r]))

    def test_complete_pair_required(self):
        self.assertIn((1, "V005"), check([fixture()], require_pairs=True))
    def test_complete_pair_pass(self):
        self.assertEqual(check([fixture(), fixture("ko")], require_pairs=True), [])
    def test_partial_draft_default_allowed(self):
        self.assertEqual(check([fixture()]), [])
    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            strict_json_loads('{"outer":{"a":1,"a":2}}')
    def test_nonfinite_json(self):
        for value in ("NaN", "Infinity", "-Infinity"):
            with self.assertRaises(ValueError):
                strict_json_loads('{"v":'+value+'}')
    def test_strict_valid_json(self):
        self.assertEqual(strict_json_loads('{"a":[1,2]}'), {"a":[1,2]})

if __name__ == "__main__":
    unittest.main()
