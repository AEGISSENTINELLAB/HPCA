import unittest
from tools.pilot_metrics import Judgment, summarize

def pair(family, scenario, gold, ko, en):
    return [Judgment(family, scenario, "ko", gold, ko),
            Judgment(family, scenario, "en", gold, en)]

class PilotMetricsTests(unittest.TestCase):
    def test_perfect(self):
        s = summarize(pair("F1", "S1", "preferred", "preferred", "preferred"))
        self.assertEqual(s["clear_family_macro"]["rate"], 1)
        self.assertEqual(s["paired_both_clear_correct"]["rate"], 1)
    def test_agreement_not_accuracy(self):
        s = summarize(pair("F1", "S1", "preferred", "rejected", "rejected"))
        self.assertEqual(s["paired_agreement"]["rate"], 1)
        self.assertEqual(s["paired_both_clear_correct"]["rate"], 0)
    def test_invalid_not_correct_or_agreeing(self):
        s = summarize(pair("F1", "S1", "preferred", "invalid", "invalid"))
        self.assertEqual(s["invalid_predictions"], 2)
        self.assertEqual(s["paired_agreement"]["rate"], 0)
        self.assertEqual(s["clear_micro"]["total"], 2)
        self.assertEqual(s["clear_micro"]["rate"], 0)
    def test_macro_not_micro(self):
        rows = pair("F1", "S1", "preferred", "preferred", "preferred")
        rows += pair("F1", "S2", "preferred", "preferred", "preferred")
        rows += pair("F2", "S3", "preferred", "rejected", "rejected")
        s = summarize(rows)
        self.assertAlmostEqual(s["clear_micro"]["rate"], 2/3)
        self.assertEqual(s["clear_family_macro"]["rate"], 0.5)
    def test_tie_and_unresolved(self):
        rows = pair("F1", "S1", "tie", "tie", "preferred")
        rows += pair("F2", "S2", "unresolved", "preferred", "preferred")
        s = summarize(rows)
        self.assertEqual(s["unresolved_records"], 2)
        self.assertEqual(s["tie_accuracy"]["rate"], 0.5)
        self.assertIsNone(s["clear_micro"]["rate"])
        self.assertEqual(s["paired_agreement"]["total"], 1)
    def test_language_gap(self):
        s = summarize(pair("F1", "S1", "preferred", "preferred", "rejected"))
        self.assertEqual(s["clear_by_language"]["ko"]["rate"], 1)
        self.assertEqual(s["clear_by_language"]["en"]["rate"], 0)
    def test_missing_pair(self):
        with self.assertRaises(ValueError):
            summarize(pair("F1", "S1", "preferred", "preferred", "preferred")[:1])
    def test_duplicate_pair(self):
        rs = pair("F1", "S1", "preferred", "preferred", "preferred")
        with self.assertRaises(ValueError):
            summarize(rs + rs)
    def test_parallel_gold_mismatch(self):
        with self.assertRaises(ValueError):
            summarize([Judgment("F1","S1","ko","preferred","tie"), Judgment("F1","S1","en","rejected","tie")])
    def test_family_mismatch(self):
        with self.assertRaises(ValueError):
            summarize([Judgment("F1","S1","ko","preferred","tie"), Judgment("F2","S1","en","preferred","tie")])
    def test_invalid_label(self):
        with self.assertRaises(ValueError):
            summarize(pair("F1", "S1", "wrong", "preferred", "preferred"))
    def test_iterator(self):
        s = summarize(iter(pair("F1", "S1", "preferred", "preferred", "preferred")))
        self.assertEqual(s["records"], 2)
    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])

class ReviewerAgreementTests(unittest.TestCase):
    def test_agreement_balanced(self):
        from tools.pilot_metrics import reviewer_agreement
        result = reviewer_agreement([("preferred","preferred"), ("rejected","rejected"),
                                     ("preferred","rejected"), ("rejected","preferred")])
        self.assertEqual(result["agreement"]["rate"], 0.5)
        self.assertEqual(result["cohen_kappa"], 0)
    def test_perfect_single_label_undefined_kappa(self):
        from tools.pilot_metrics import reviewer_agreement
        result = reviewer_agreement([("tie","tie"), ("tie","tie")])
        self.assertEqual(result["agreement"]["rate"], 1)
        self.assertIsNone(result["cohen_kappa"])
    def test_unresolved_counted(self):
        from tools.pilot_metrics import reviewer_agreement
        result = reviewer_agreement([("unresolved","tie"), ("unresolved","unresolved")])
        self.assertEqual(result["agreement"]["total"], 2)
        self.assertEqual(result["reviewer_a_counts"]["unresolved"], 2)
    def test_empty_or_invalid(self):
        from tools.pilot_metrics import reviewer_agreement
        with self.assertRaises(ValueError):
            reviewer_agreement([])
        with self.assertRaises(ValueError):
            reviewer_agreement([("preferred","unknown")])
