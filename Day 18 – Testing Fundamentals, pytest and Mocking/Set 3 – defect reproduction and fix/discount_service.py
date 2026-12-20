MAX_DISCOUNT_PERCENT = 25
redemption_log = []
def calculate_final_price(price, coupon_percent=0, loyalty_percent=0):
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise ValueError("Price must be a number")
    if price <= 0:
        raise ValueError("Price must be greater than zero")
    if not isinstance(coupon_percent, (int, float)) or isinstance(coupon_percent, bool):
        raise ValueError("Coupon discount must be a number")
    if not isinstance(loyalty_percent, (int, float)) or isinstance(loyalty_percent, bool):
        raise ValueError("Loyalty discount must be a number")
    if not 0 <= coupon_percent <= 100:
        raise ValueError("Coupon discount must be between 0 and 100")
    if not 0 <= loyalty_percent <= 100:
        raise ValueError("Loyalty discount must be between 0 and 100")
    total_percent = min(coupon_percent + loyalty_percent, MAX_DISCOUNT_PERCENT)
    discount_amount = price * total_percent / 100
    final_price = round(price - discount_amount, 2)
    redemption_log.append({"price": price, "discount_percent": total_percent, "final_price": final_price})
    return final_price