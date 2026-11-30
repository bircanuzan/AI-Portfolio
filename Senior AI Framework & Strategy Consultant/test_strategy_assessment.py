import unittest
from dataclasses import replace
from strategy_assessment import assess, CASES

class StrategyTests(unittest.TestCase):
    def test_business_case(self):
        result=assess(CASES[0],[3]*6,True)
        self.assertEqual(result["annual_gross_benefit_aed"],480000)
        self.assertEqual(result["first_year_net_aed"],375000)
        self.assertTrue(result["decision"].startswith("CANDIDATE"))
    def test_high_risk_blocked(self):
        self.assertTrue(assess(CASES[2],[5]*6,True)["decision"].startswith("BLOCK"))
    def test_unverified_controls_blocked(self):
        self.assertTrue(assess(CASES[0],[5]*6,False)["decision"].startswith("BLOCK"))
    def test_low_readiness(self):
        self.assertTrue(assess(CASES[0],[2]*6,True)["decision"].startswith("DEFER"))
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            assess(replace(CASES[0],adoption=1.5),[3]*6,True)
    def test_weak_value(self):
        self.assertTrue(assess(replace(CASES[0],volume=0),[3]*6,True)["decision"].startswith("REVIEW"))

if __name__ == "__main__":
    unittest.main()
