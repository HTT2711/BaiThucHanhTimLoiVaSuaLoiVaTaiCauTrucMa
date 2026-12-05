from orders import Order, calc_total


def test_calc_total_invalid_coupon():
    """D5 / R2: mã giảm giá không hợp lệ thì không giảm giá."""
    order = Order(1, "Ann", [{"name": "Sách", "price": 100, "qty": 1}], "INVALID")
    assert calc_total(order) == 140.0
