
import unittest
from analytics.log_processor import (
    error_counts_per_hour,
    first_ten_errors,
    group_errors_by_service,
    average_response_time,
    maximum_response_time,
    maximum_using_builtin,
    comprehension_errors,
    loop_errors,
    combined_records
)

class TestLogAnalytics(unittest.TestCase):
    def setUp(self):
        self.records = [
            {"timestamp": "2026-12-21 09:00:00", "hour": "2026-12-21 09", "level": "ERROR", "service": "Payment", "response_time": 450, "message": "Timeout"},
            {"timestamp": "2026-12-21 09:10:00", "hour": "2026-12-21 09", "level": "INFO", "service": "Auth", "response_time": 100, "message": "Login"},
            {"timestamp": "2026-12-21 10:00:00", "hour": "2026-12-21 10", "level": "ERROR", "service": "Payment", "response_time": 700, "message": "Failed"},
            {"timestamp": "2026-12-21 10:10:00", "hour": "2026-12-21 10", "level": "ERROR", "service": "Order", "response_time": 600, "message": "Error"}
        ]

    def test_error_counts(self):
        self.assertEqual(error_counts_per_hour(self.records), {"2026-12-21 09": 1, "2026-12-21 10": 2})

    def test_first_ten_errors(self):
        self.assertEqual(len(first_ten_errors(self.records)), 3)

    def test_group_errors(self):
        grouped = group_errors_by_service(self.records)
        self.assertEqual(len(grouped["Payment"]), 2)
        self.assertEqual(len(grouped["Order"]), 1)

    def test_average_response(self):
        self.assertEqual(average_response_time(self.records), {"Payment": 575.0, "Auth": 100.0, "Order": 600.0})

    def test_maximum_reduce(self):
        self.assertEqual(maximum_response_time(self.records), 700)

    def test_maximum_builtin(self):
        self.assertEqual(maximum_using_builtin(self.records), 700)

    def test_comprehension_loop(self):
        self.assertEqual(comprehension_errors(self.records), loop_errors(self.records))

    def test_chain(self):
        self.assertEqual(len(combined_records(self.records[:2], self.records[2:])), 4)

if __name__ == "__main__":
    unittest.main()
