from orders import Order, calc_total


def test_calc_total_invalid_coupon():
    """D5 / R2: mã giảm giá không hợp lệ thì không giảm giá."""
    order = Order(1, "Ann", [{"name": "Sách", "price": 100, "qty": 1}], "INVALID")
    assert calc_total(order) == 140.0


def test_calc_total_rounding_two_decimals():
    """D6 / R5: tổng thanh toán làm tròn 2 chữ số thập phân ở bước cuối."""
    order = Order(1, "Ann", [{"name": "Cáp", "price": 19.99, "qty": 3}])
    assert calc_total(order) == 95.97
