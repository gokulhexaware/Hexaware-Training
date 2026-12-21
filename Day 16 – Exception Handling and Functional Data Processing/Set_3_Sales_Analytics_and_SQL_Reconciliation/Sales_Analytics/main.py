
from analytics.sales_processor import (
    load_sales,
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

def main():
    records, errors = load_sales("data/sales.csv")
    print("\nSALES ANALYTICS REPORT")
    print("=" * 45)
    print("Valid records:", len(records))
    print("Rejected records:", len(errors))
    print("\n1. REVENUE PER CATEGORY")
    for category, revenue in revenue_per_category(records).items():
        print(category, ":", round(revenue, 2))
    print("\n2. TOP 3 CUSTOMERS")
    for customer, revenue in top_customers(records, 3):
        print(customer, ":", round(revenue, 2))
    print("\n3. HIGH AND LOW VALUE ORDERS")
    high, low = partition_orders(records, 5000)
    print("High value orders:", len(high))
    print("Low value orders:", len(low))
    print("High value order IDs:", [record["order_id"] for record in high])
    print("\n4. MONTH-WISE SALES")
    for month, revenue in monthly_sales(records).items():
        print(month, ":", round(revenue, 2))
    print("\n5. REPEAT CUSTOMERS")
    for customer, count in repeat_customers(records).items():
        print(customer, ":", count, "orders")
    print("\n6. AVERAGE BASKET VALUE")
    print(round(average_basket(records), 2))
    print("\nAVERAGE REVENUE PER CATEGORY")
    for category, average in average_revenue_per_category(records).items():
        print(category, ":", average)
    print("\nREGION AND CITY ORDER COUNTS")
    for region, cities in regional_city_orders(records).items():
        print(region)
        for city, count in cities.items():
            print(" ", city, ":", count)
    print("\nTOTAL SALES REVENUE")
    print(total_revenue(records))
    print("\nDATA QUALITY SUMMARY")
    print("Rejected records:", len(errors))
    for error in errors:
        print(error)

if __name__ == "__main__":
    main()
