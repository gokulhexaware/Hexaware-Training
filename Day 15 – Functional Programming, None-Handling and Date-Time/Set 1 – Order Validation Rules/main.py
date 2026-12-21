
from functools import reduce
from validations.order_rules import valid_amount, valid_pincode, stock_available, coupon_not_expired, payment_allowed
from utils.functional_helpers import and_, or_, negate
from calculators.tax_calculator import tamil_nadu_tax, kerala_tax, karnataka_tax
from services.order_service import find_order_by_id, get_order_amount
orders = [
    {"id": 101, "amount": 1500, "pincode": "641001", "stock": True, "coupon_expiry": "2027-12-31", "payment": "UPI"},
    {"id": 102, "amount": 2500, "pincode": "600001", "stock": True, "coupon_expiry": "2026-01-01", "payment": "CARD"},
    {"id": 103, "amount": 0, "pincode": "641002", "stock": True, "coupon_expiry": "2027-12-31", "payment": "UPI"},
    {"id": 104, "amount": 3000, "pincode": "123", "stock": True, "coupon_expiry": "2027-12-31", "payment": "CARD"},
    {"id": 105, "amount": 1200, "pincode": "641003", "stock": False, "coupon_expiry": "2027-12-31", "payment": "COD"},
    {"id": 106, "amount": 1800, "pincode": "600002", "stock": True, "coupon_expiry": "2027-12-31", "payment": "CARD"},
    {"id": 107, "amount": 2200, "pincode": "641004", "stock": True, "coupon_expiry": "2027-12-31", "payment": "CASH"},
    {"id": 108, "amount": 4500, "pincode": "600003", "stock": True, "coupon_expiry": "2027-12-31", "payment": "UPI"},
    {"id": 109, "amount": 900, "pincode": "641005", "stock": True, "coupon_expiry": "2027-12-31", "payment": "CARD"},
    {"id": 110, "amount": 3500, "pincode": "600004", "stock": True, "coupon_expiry": "2027-12-31", "payment": "UPI"}
]
validate_order = and_(valid_amount, valid_pincode, stock_available, coupon_not_expired, payment_allowed)
valid_orders = list(filter(validate_order, orders))
invalid_orders = list(filter(negate(validate_order), orders))
print("ORDER VALIDATION RESULTS")
print("\nVALID ORDERS")
for order in valid_orders:
    print(f"Order {order['id']} - Rs.{order['amount']}")
print("\nINVALID ORDERS")
for order in invalid_orders:
    print(f"Order {order['id']}")
amounts = list(map(lambda order: order["amount"], valid_orders))
total_payable = reduce(lambda total, amount: total + amount, amounts, 0)
highest_order = reduce(max, amounts, 0)
print("\nORDER CALCULATIONS")
print("Total Payable:", total_payable)
print("Highest Order Value:", highest_order)
print("\nALTERNATIVE VALIDATION")
alternative_rule = or_(valid_amount, stock_available)
print("Order 101:", alternative_rule(orders[0]))
print("\nSTATE TAX CALCULATORS")
print("Tamil Nadu Tax on Rs.1000:", tamil_nadu_tax(1000))
print("Kerala Tax on Rs.1000:", kerala_tax(1000))
print("Karnataka Tax on Rs.1000:", karnataka_tax(1000))
print("\nORDER SEARCH USING WALRUS OPERATOR")
if order := find_order_by_id(orders, 105):
    print("Order found:", order["id"])
else:
    print("Order not found")
if order := find_order_by_id(orders, 999):
    print("Order found:", order["id"])
else:
    print("Order not found")
print("\nRESULT STYLE HANDLING")
print(get_order_amount(orders, 101))
print(get_order_amount(orders, 999))
