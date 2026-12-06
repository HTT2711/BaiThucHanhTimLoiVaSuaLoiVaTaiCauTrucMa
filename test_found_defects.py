from orders import Order, calc_total, cancel_order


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