
from orders import Order, add_item, load_orders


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
