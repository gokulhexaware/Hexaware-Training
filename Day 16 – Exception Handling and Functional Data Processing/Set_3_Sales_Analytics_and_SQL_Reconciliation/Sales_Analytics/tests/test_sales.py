
import unittest
from analytics.sales_processor import (
    DataQualityError,
    revenue_per_category,
    top_customers,
    partition_orders,
    monthly_sales,
    repeat_customers,
    average_basket,
    average_revenue_per_category,
    regional_city_orders,
    total_revenue
)

class TestSalesAnalytics(unittest.TestCase):
    def setUp(self):
        self.records = [
            {"order_id": "1", "customer": "Arun", "category": "Electronics", "price": 1000, "quantity": 2, "revenue": 2000, "order_date": "2026-01-10", "region": "South", "city": "Chennai"},
            {"order_id": "2", "customer": "Bala", "category": "Clothing", "price": 500, "quantity": 2, "revenue": 1000, "order_date": "2026-01-15", "region": "South", "city": "Coimbatore"},
            {"order_id": "3", "customer": "Arun", "category": "Electronics", "price": 3000, "quantity": 2, "revenue": 6000, "order_date": "2026-02-05", "region": "South", "city": "Chennai"}
        ]

    def test_category_revenue(self):
        self.assertEqual(revenue_per_category(self.records), {"Electronics": 8000, "Clothing": 1000})

    def test_top_customers(self):
        self.assertEqual(top_customers(self.records, 1), [("Arun", 8000)])

    def test_partition(self):
        high, low = partition_orders(self.records, 5000)
        self.assertEqual(len(high), 1)
        self.assertEqual(len(low), 2)

    def test_monthly_sales(self):
        self.assertEqual(monthly_sales(self.records), {"2026-01": 3000, "2026-02": 6000})

    def test_repeat_customers(self):
        self.assertEqual(repeat_customers(self.records), {"Arun": 2})

    def test_average_basket(self):
        self.assertEqual(average_basket(self.records), 3000)

    def test_average_category(self):
        self.assertEqual(average_revenue_per_category(self.records), {"Electronics": 4000, "Clothing": 1000})

    def test_regional_city_counts(self):
        self.assertEqual(regional_city_orders(self.records), {"South": {"Chennai": 2, "Coimbatore": 1}})

    def test_total_revenue(self):
        self.assertEqual(total_revenue(self.records), 9000)

    def test_data_quality_error(self):
        self.assertTrue(issubclass(DataQualityError, Exception))

if __name__ == "__main__":
    unittest.main()
