import pytest
from orders import (
    Order, add_item, calc_total, cancel_order,
    find_orders_by_customer, paginate,
    average_order_value, total_revenue,
    load_orders, invoice_text
)


def test_paginate_second_page():
    assert paginate([0, 1, 2, 3, 4, 5], 2, 3) == [3, 4, 5]


def test_average_empty_orders():
    assert average_order_value([]) == 0


def test_order_default_items_not_shared():
    """D9 / R11: hai đơn không kèm mặt hàng không được dùng chung danh sách."""
    a = Order(1, "Ann")
    b = Order(2, "Bob")
    add_item(a, "Bút", 100)
    assert b.items == []
    assert a.items is not b.items


def test_load_orders_closes_file(tmp_path, monkeypatch):
    """D10 / R12: tệp JSON phải được đóng sau khi đọc."""
    path = tmp_path / "orders.json"
    path.write_text('[{"id": 1, "customer": "Ann"}]', encoding="utf-8")
    opened = []
    real_open = open

    def tracking_open(*args, **kwargs):
        f = real_open(*args, **kwargs)
        opened.append(f)
        return f

    monkeypatch.setattr("builtins.open", tracking_open)
    orders = load_orders(str(path))
    assert opened and all(f.closed for f in opened)
    assert orders[0].items == [] and orders[0].coupon is None


def test_d1_free_shipping_exact_500():
    """D1 / R4: Đơn sau giảm đúng 500 được miễn phí vận chuyển (30)."""
    order = Order(101, "Ann", [{"name": "Ghế", "price": 500, "qty": 1}])
    assert calc_total(order) == 550.0


def test_d1_shipping_below_500():
    """D1 / R4: Đơn sau giảm 499 (< 500) vẫn tính phí vận chuyển 30."""
    order = Order(102, "Ann", [{"name": "Món A", "price": 499, "qty": 1}])
    assert calc_total(order) == 578.9


def test_d2_cancel_paid_order_succeeds():
    """D2 / R6: Đơn trạng thái paid hủy được và chuyển thành cancelled."""
    o = Order(11, "Ann", [])
    o.status = "paid"
    assert cancel_order(o) is True
    assert o.status == "cancelled"


def test_d2_cancel_delivered_order_rejected():
    """D2 / R6: Đơn đã delivered không thể hủy."""
    o = Order(12, "Ann", [])
    o.status = "delivered"
    assert cancel_order(o) is False
    assert o.status == "delivered"