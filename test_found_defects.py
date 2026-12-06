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


def test_calc_total_fixed50_not_negative():
    """D5 / R2: FIXED50 trừ không nhỏ hơn 0."""
    order = Order(1, "Ann", [{"name": "Bút", "price": 30, "qty": 1}], "FIXED50")
    assert calc_total(order) == 30.0


def test_find_customer_exact_match_only():
    """D7 / R7: so khớp chính xác toàn bộ tên, không phân biệt hoa thường."""
    orders = [Order(1, "Ann"), Order(2, "Anna"), Order(3, "ann")]
    assert [o.id for o in find_orders_by_customer(orders, "Ann")] == [1, 3]
def test_calc_total_rounding_two_decimals():
    """D6 / R5: tổng thanh toán làm tròn 2 chữ số thập phân ở bước cuối."""
    order = Order(1, "Ann", [{"name": "Cáp", "price": 19.99, "qty": 3}])
    assert calc_total(order) == 95.97


def test_invoice_text_characterization():
    """Characterization test bảo vệ hành vi hiện tại của invoice_text."""
    order = Order(1, "Ann", [{"name": "Bút", "price": 100, "qty": 2}], "SAVE10")
    assert invoice_text(order) == (
        "Đơn hàng #1\nKhách: Ann\nBút x2 = 200\nMã giảm giá: SAVE10\nTổng: 228.0"
    )
