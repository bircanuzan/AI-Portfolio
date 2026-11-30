import unittest
from evaluate import load, reference, grade, run, match

class EvaluationTests(unittest.TestCase):
    def test_reference_reconciles(self):
        case=load()
        self.assertEqual(reference(case["inputs"]),case["reference"])
    def test_expected_candidate_scores(self):
        good,bad=run()
        self.assertEqual(good["auto_points"],40)
        self.assertLess(bad["auto_points"],40)
        self.assertIsNone(good["manual_points"])
    def test_missing_and_boolean_type(self):
        self.assertEqual(grade({},{"x":1})["auto_points"],0)
        self.assertFalse(match(1,True))
    def test_critical_gate(self):
        self.assertTrue(grade({"release":"APPROVE"},{"release":"BLOCK"},"release")["critical_fail"])

if __name__=="__main__":
    unittest.main()
