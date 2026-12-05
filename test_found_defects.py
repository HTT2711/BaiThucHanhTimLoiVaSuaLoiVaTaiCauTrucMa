import pytest
from orders import (
    Order, add_item, calc_total, cancel_order,
    find_orders_by_customer, paginate,
    average_order_value, total_revenue,
    load_orders, invoice_text
)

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

def test_paginate_second_page():
    assert paginate([0, 1, 2, 3, 4, 5], 2, 3) == [3, 4, 5]

def test_average_empty_orders():
    assert average_order_value([]) == 0
