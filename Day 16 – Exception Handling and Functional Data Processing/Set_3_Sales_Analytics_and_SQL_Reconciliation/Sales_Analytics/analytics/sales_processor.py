
import csv
from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean

class DataQualityError(Exception):
    pass

def load_sales(file_path):
    records = []
    errors = []
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                if not row["price"] or not row["price"].strip():
                    raise DataQualityError(f"Missing price for order {row['order_id']}")
                price = float(row["price"])
                quantity = int(row["quantity"])
                if price < 0 or quantity <= 0:
                    raise DataQualityError(f"Invalid price or quantity for order {row['order_id']}")
                row["price"] = price
                row["quantity"] = quantity
                row["revenue"] = price * quantity
                records.append(row)
            except DataQualityError as error:
                errors.append(str(error))
                print("DATA QUALITY ERROR:", error)
            except (ValueError, KeyError) as error:
                errors.append(str(error))
                print("INVALID RECORD:", error)
    return records, errors

def revenue_per_category(records):
    totals = Counter()
    for record in records:
        totals[record["category"]] += record["revenue"]
    return dict(totals)

def top_customers(records, n=3):
    totals = Counter()
    for record in records:
        totals[record["customer"]] += record["revenue"]
    return totals.most_common(n)

def partition_orders(records, threshold=5000):
    high_value = [record for record in records if record["revenue"] >= threshold]
    low_value = [record for record in records if record["revenue"] < threshold]
    return high_value, low_value

def monthly_sales(records):
    sorted_records = sorted(records, key=lambda record: record["order_date"][:7])
    return {
        month: round(sum(record["revenue"] for record in group), 2)
        for month, group in groupby(sorted_records, key=lambda record: record["order_date"][:7])
    }

def repeat_customers(records):
    counts = Counter(record["customer"] for record in records)
    return {customer: count for customer, count in counts.items() if count > 1}

def average_basket(records):
    basket_values = (record["revenue"] for record in records)
    return round(mean(basket_values), 2) if records else 0

def average_revenue_per_category(records):
    grouped = defaultdict(list)
    for record in records:
        grouped[record["category"]].append(record["revenue"])
    return {category: round(mean(values), 2) for category, values in grouped.items()}

def regional_city_orders(records):
    regions = {
        region: {
            city: sum(1 for record in group if record["city"] == city)
            for city in sorted({record["city"] for record in records if record["region"] == region})
        }
        for region in sorted({record["region"] for record in records})
        for group in [records]
    }
    return regions

def category_revenue_generator(records):
    return (record["revenue"] for record in records)

def total_revenue(records):
    return round(sum(category_revenue_generator(records)), 2)
