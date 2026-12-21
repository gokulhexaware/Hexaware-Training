
import unittest
from datetime import date, datetime, timezone
from models.invoice import Invoice
from services.date_service import calculate_due_date, calculate_overdue_days, next_working_day, find_invoice_by_id, get_invoice, get_overdue_invoices
from utils.timezone_utils import convert_timezone
class TestInvoiceCalculator(unittest.TestCase):
    def setUp(self):
        self.invoices = [
            Invoice(201, "Arun", 12000, date(2026, 10, 1), datetime(2026, 10, 1, 10, 0, tzinfo=timezone.utc)),
            Invoice(202, "Bala", 8000, date(2026, 11, 1), datetime(2026, 11, 1, 10, 0, tzinfo=timezone.utc)),
            Invoice(203, "Kavin", 10000, date(2026, 11, 21), datetime(2026, 11, 21, 10, 0, tzinfo=timezone.utc)),
            Invoice(204, "Ravi", 6000, date(2026, 11, 22), datetime(2026, 11, 22, 10, 0, tzinfo=timezone.utc)),
            Invoice(205, "Mani", 15000, date(2026, 10, 15), datetime(2026, 10, 15, 10, 0, tzinfo=timezone.utc))
        ]
    def test_due_date(self):
        self.assertEqual(calculate_due_date(date(2026, 11, 1)), date(2026, 12, 1))
    def test_due_date_month_boundary(self):
        self.assertEqual(calculate_due_date(date(2026, 12, 15)), date(2027, 1, 14))
    def test_due_date_year_boundary(self):
        self.assertEqual(calculate_due_date(date(2026, 12, 31)), date(2027, 1, 30))
    def test_overdue_days(self):
        self.assertEqual(calculate_overdue_days(date(2026, 11, 1), date(2026, 12, 21)), 20)
    def test_not_yet_overdue(self):
        self.assertEqual(calculate_overdue_days(date(2026, 11, 22), date(2026, 12, 21)), 0)
    def test_due_today(self):
        self.assertEqual(calculate_overdue_days(date(2026, 11, 21), date(2026, 12, 21)), 0)
    def test_one_day_overdue(self):
        self.assertEqual(calculate_overdue_days(date(2026, 11, 21), date(2026, 12, 22)), 1)
    def test_next_working_day(self):
        holidays = [date(2026, 12, 25)]
        self.assertEqual(next_working_day(date(2026, 12, 24), holidays), date(2026, 12, 28))
    def test_normal_working_day(self):
        self.assertEqual(next_working_day(date(2026, 12, 21), []), date(2026, 12, 22))
    def test_find_invoice(self):
        self.assertEqual(find_invoice_by_id(self.invoices, 201), self.invoices[0])
    def test_missing_invoice(self):
        self.assertIsNone(find_invoice_by_id(self.invoices, 999))
    def test_result_success(self):
        result = get_invoice(self.invoices, 201)
        self.assertTrue(result["success"])
        self.assertEqual(result["invoice"].invoice_id, 201)
    def test_result_failure(self):
        result = get_invoice(self.invoices, 999)
        self.assertFalse(result["success"])
        self.assertIsNone(result["invoice"])
    def test_overdue_sorting(self):
        overdue = get_overdue_invoices(self.invoices, date(2026, 12, 21))
        self.assertEqual([invoice.invoice_id for invoice, days in overdue], [201, 205, 202])
    def test_overdue_days_sorting(self):
        overdue = get_overdue_invoices(self.invoices, date(2026, 12, 21))
        self.assertEqual([days for invoice, days in overdue], [51, 37, 20])
    def test_kolkata_conversion(self):
        timestamp = datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc)
        converted = convert_timezone(timestamp, "Asia/Kolkata")
        self.assertEqual(converted.hour, 15)
        self.assertEqual(converted.minute, 30)
    def test_new_york_conversion(self):
        timestamp = datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc)
        converted = convert_timezone(timestamp, "America/New_York")
        self.assertEqual(converted.hour, 5)
    def test_summer_daylight_time(self):
        timestamp = datetime(2026, 7, 1, 12, 0, tzinfo=timezone.utc)
        converted = convert_timezone(timestamp, "America/New_York")
        self.assertEqual(converted.hour, 8)
    def test_naive_datetime_rejected(self):
        timestamp = datetime(2026, 12, 21, 10, 0)
        with self.assertRaises(ValueError):
            convert_timezone(timestamp, "Asia/Kolkata")
if __name__ == "__main__":
    unittest.main()
