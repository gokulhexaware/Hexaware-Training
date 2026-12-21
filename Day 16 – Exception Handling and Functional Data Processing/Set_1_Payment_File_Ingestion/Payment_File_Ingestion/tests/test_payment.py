
import unittest
from payment.processor import parse_payment
from payment.exceptions import ValidationError, ReconciliationError, InvalidAmountError

class TestPayment(unittest.TestCase):
    def test_valid_payment(self):
        row = {"payment_id": "1", "amount": "500", "payment_mode": "UPI", "status": "SUCCESS"}
        self.assertEqual(parse_payment(row)["amount"], 500)

    def test_invalid_payment_id(self):
        row = {"payment_id": "ABC", "amount": "500", "payment_mode": "UPI", "status": "SUCCESS"}
        with self.assertRaises(ValidationError):
            parse_payment(row)

    def test_invalid_amount_text(self):
        row = {"payment_id": "2", "amount": "ABC", "payment_mode": "UPI", "status": "SUCCESS"}
        with self.assertRaises(InvalidAmountError):
            parse_payment(row)

    def test_negative_amount(self):
        row = {"payment_id": "3", "amount": "-100", "payment_mode": "CARD", "status": "SUCCESS"}
        with self.assertRaises(InvalidAmountError):
            parse_payment(row)

    def test_missing_column(self):
        row = {"payment_id": "4", "amount": "500", "status": "SUCCESS"}
        with self.assertRaises(ValidationError):
            parse_payment(row)

    def test_invalid_mode(self):
        row = {"payment_id": "5", "amount": "500", "payment_mode": "WALLET", "status": "SUCCESS"}
        with self.assertRaises(ValidationError):
            parse_payment(row)

    def test_invalid_status(self):
        row = {"payment_id": "6", "amount": "500", "payment_mode": "UPI", "status": "PENDING"}
        with self.assertRaises(ReconciliationError):
            parse_payment(row)

if __name__ == "__main__":
    unittest.main()
