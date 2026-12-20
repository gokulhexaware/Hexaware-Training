
def calculate_final_price(price, coupon_percent=0, loyalty_percent=0):
    coupon_discount = price * coupon_percent / 100
    loyalty_discount = price * loyalty_percent / 100
    total_discount = coupon_discount + loyalty_discount
    if coupon_percent > 0 and loyalty_percent > 0:
        total_discount += coupon_discount
    return round(price - total_discount, 2)