
from datetime import date
def valid_amount(order):
    return order["amount"] > 0
def valid_pincode(order):
    return len(order["pincode"]) == 6 and order["pincode"].isdigit()
def stock_available(order):
    return order["stock"] is True
def coupon_not_expired(order):
    return date.fromisoformat(order["coupon_expiry"]) >= date.today()
def payment_allowed(order):
    return order["payment"] in {"UPI", "CARD", "COD"}
