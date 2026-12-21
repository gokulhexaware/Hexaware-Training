
import unittest
from validations.order_rules import valid_amount, valid_pincode, stock_available, coupon_not_expired, payment_allowed
from utils.functional_helpers import and_, or_, negate
from calculators.tax_calculator import tamil_nadu_tax, kerala_tax, karnataka_tax
from services.order_service import find_order_by_id, get_order_amount
class TestOrderValidation(unittest.TestCase):
    def setUp(self):
        self.order = {
            "id": 101,
            "amount": 1500,
            "pincode": "641001",
            "stock": True,
            "coupon_expiry": "2027-12-31",
            "payment": "UPI"
        }
        self.orders = [self.order]
    def test_valid_amount(self):
        self.assertTrue(valid_amount(self.order))
    def test_invalid_amount(self):
        self.order["amount"] = 0
        self.assertFalse(valid_amount(self.order))
    def test_negative_amount(self):
        self.order["amount"] = -100
        self.assertFalse(valid_amount(self.order))
    def test_valid_pincode(self):
        self.assertTrue(valid_pincode(self.order))
    def test_invalid_pincode(self):
        self.order["pincode"] = "123"
        self.assertFalse(valid_pincode(self.order))
    def test_non_numeric_pincode(self):
        self.order["pincode"] = "ABC123"
        self.assertFalse(valid_pincode(self.order))
    def test_stock_available(self):
        self.assertTrue(stock_available(self.order))
    def test_stock_unavailable(self):
        self.order["stock"] = False
        self.assertFalse(stock_available(self.order))
    def test_coupon_not_expired(self):
        self.assertTrue(coupon_not_expired(self.order))
    def test_coupon_expired(self):
        self.order["coupon_expiry"] = "2026-01-01"
        self.assertFalse(coupon_not_expired(self.order))
    def test_payment_allowed(self):
        self.assertTrue(payment_allowed(self.order))
    def test_payment_not_allowed(self):
        self.order["payment"] = "CASH"
        self.assertFalse(payment_allowed(self.order))
    def test_and_helper(self):
        rule = and_(valid_amount, valid_pincode, stock_available)
        self.assertTrue(rule(self.order))
    def test_or_helper(self):
        rule = or_(valid_amount, stock_available)
        self.assertTrue(rule(self.order))
    def test_negate_helper(self):
        rule = negate(valid_amount)
        self.assertFalse(rule(self.order))
    def test_tax_calculators(self):
        self.assertEqual(tamil_nadu_tax(1000), 1050)
        self.assertEqual(kerala_tax(1000), 1080)
        self.assertEqual(karnataka_tax(1000), 1100)
    def test_find_existing_order(self):
        self.assertEqual(find_order_by_id(self.orders, 101), self.order)
    def test_find_missing_order(self):
        self.assertIsNone(find_order_by_id(self.orders, 999))
    def test_result_success(self):
        result = get_order_amount(self.orders, 101)
        self.assertTrue(result["success"])
        self.assertEqual(result["amount"], 1500)
    def test_result_failure(self):
        result = get_order_amount(self.orders, 999)
        self.assertFalse(result["success"])
        self.assertIsNone(result["amount"])
if __name__ == "__main__":
    unittest.main()
