
import unittest
from discounts.discount_rules import DiscountRule, early_bird, sibling, scholarship, apply_discounts
from services.fee_service import Student
from transformations.fee_transformations import calculate_original_fees, calculate_refactored_fees
from utils.closure_examples import create_late_binding_functions, create_fixed_functions
class TestFeeEngine(unittest.TestCase):
    def test_early_bird_discount(self):
        self.assertEqual(early_bird(10000), 9000)
    def test_sibling_discount(self):
        self.assertEqual(sibling(10000), 9500)
    def test_scholarship_discount(self):
        self.assertEqual(scholarship(10000), 8500)
    def test_discount_rule_is_callable(self):
        rule = DiscountRule("Test", 10)
        self.assertTrue(callable(rule))
        self.assertEqual(rule(1000), 900)
    def test_combined_discounts(self):
        result = apply_discounts(10000, [early_bird, sibling, scholarship])
        self.assertEqual(result, 7267.5)
    def test_discount_order(self):
        rules = [early_bird, sibling, scholarship]
        self.assertEqual([rule.name for rule in rules], ["Early Bird", "Sibling", "Scholarship"])
        amount = 10000
        results = []
        for rule in rules:
            amount = rule(amount)
            results.append(amount)
        self.assertEqual(results, [9000, 8550, 7267.5])
    def test_bound_method(self):
        student = Student("Arun", 25000)
        self.assertEqual(Student.get_fee(student), 25000)
    def test_constructor_reference(self):
        student = Student("Bala", 18000)
        self.assertEqual(student.name, "Bala")
        self.assertEqual(student.fee, 18000)
    def test_procedural_and_refactored_results(self):
        students = [
            {"name": "Arun", "fee": 25000, "attendance": 90, "scholarship": True},
            {"name": "Bala", "fee": 18000, "attendance": 80, "scholarship": False},
            {"name": "Kavin", "fee": 30000, "attendance": 60, "scholarship": True}
        ]
        self.assertEqual(calculate_original_fees(students), calculate_refactored_fees(students))
    def test_late_binding(self):
        functions = create_late_binding_functions()
        self.assertEqual([function(1000) for function in functions], [300, 300, 300])
    def test_fixed_closure(self):
        functions = create_fixed_functions()
        self.assertEqual([function(1000) for function in functions], [100, 200, 300])
if __name__ == "__main__":
    unittest.main()
