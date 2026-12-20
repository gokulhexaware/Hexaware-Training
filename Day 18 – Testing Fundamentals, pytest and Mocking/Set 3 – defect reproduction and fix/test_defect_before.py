from discount_service_before import calculate_final_price
def test_coupon_and_loyalty_discount_should_not_apply_coupon_twice():
    result = calculate_final_price(10000, 20, 10)
    assert result == 7500