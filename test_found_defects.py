import pytest
from orders import Order, calc_total, paginate


def test_paginate_boundaries():
    """D3 / R8: kiểm tra trang 2, trang vượt quá dữ liệu và size < 1."""
    assert paginate([10, 20, 30], 2, 2) == [30]
    assert paginate([10, 20, 30], 5, 2) == []
    with pytest.raises(ValueError):
        paginate([10, 20, 30], 1, 0)


def test_calc_total_invalid_coupon():
    """D4 / R2: mã giảm giá không hợp lệ thì không giảm."""
    order = Order(1, "Ann", [{"name": "A", "price": 100, "qty": 1}], "INVALID")
    assert calc_total(order) == 140.0