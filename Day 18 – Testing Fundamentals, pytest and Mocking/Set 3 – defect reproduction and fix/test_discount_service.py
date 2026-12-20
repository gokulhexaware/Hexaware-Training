import pytest
from discount_service import calculate_final_price, redemption_log
@pytest.fixture(autouse=True)
def reset_redemption_log():
    redemption_log.clear()
    yield
    redemption_log.clear()
def test_coupon_discount_only():
    assert calculate_final_price(10000, 20, 0) == 8000
def test_loyalty_discount_only():
    assert calculate_final_price(10000, 0, 10) == 9000
def test_coupon_and_loyalty_discount():
    assert calculate_final_price(10000, 20, 10) == 7500
def test_discount_cap_is_applied():
    assert calculate_final_price(10000, 40, 30) == 7500
@pytest.mark.parametrize("coupon,loyalty,expected", [
    (10, 5, 8500),
    (15, 5, 8000),
    (20, 5, 7500),
    (0, 0, 10000),
    (25, 0, 7500),
    (0, 25, 7500)
])
def test_discount_combinations(coupon, loyalty, expected):
    assert calculate_final_price(10000, coupon, loyalty) == expected
def test_zero_price_is_invalid():
    with pytest.raises(ValueError):
        calculate_final_price(0, 10, 5)
def test_negative_price_is_invalid():
    with pytest.raises(ValueError):
        calculate_final_price(-1000, 10, 5)
def test_invalid_coupon_discount():
    with pytest.raises(ValueError):
        calculate_final_price(10000, 110, 5)
def test_negative_loyalty_discount():
    with pytest.raises(ValueError):
        calculate_final_price(10000, 10, -5)
def test_invalid_price_type():
    with pytest.raises(ValueError):
        calculate_final_price("10000", 10, 5)
def test_invalid_coupon_type():
    with pytest.raises(ValueError):
        calculate_final_price(10000, "20", 5)
def test_redemption_log_records_discount():
    calculate_final_price(10000, 20, 5)
    assert len(redemption_log) == 1
    assert redemption_log[0]["final_price"] == 7500
def test_redemption_log_resets_between_tests():
    assert redemption_log == []
def test_discount_is_not_applied_twice():
    assert calculate_final_price(10000, 20, 10) == 7500