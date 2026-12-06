"""orders.py - Xử lý đơn hàng cho một cửa hàng nhỏ (mã xuất phát cho bài thực hành)."""
import json

RATES = {"SAVE10": 0.1, "SAVE20": 0.2}
FIXED_DISCOUNT = 50
FREE_SHIP_THRESHOLD = 500
SHIPPING_FEE = 30
FREE_SHIPPING_FEE = 0
TAX_RATE = 0.1


class Order:
    def __init__(self, id, customer, items=None, coupon=None):
        self.id = id
        self.customer = customer
        self.items = [] if items is None else items
        self.coupon = coupon
        self.status = "new"


def add_item(order, name, price, qty=1):
    order.items.append({"name": name, "price": price, "qty": qty})


def calc_subtotal(order):
    """Tính tổng phụ của đơn hàng."""
    return sum(item["price"] * item["qty"] for item in order.items)


def apply_discount(subtotal, coupon):
    """Áp dụng mã giảm giá và giữ tổng sau giảm không âm."""
    if coupon == "FIXED50":
        return max(0, subtotal - FIXED_DISCOUNT)
    if coupon in RATES:
        return subtotal - subtotal * RATES[coupon]
    return subtotal


def calc_total(order):
    subtotal = apply_discount(calc_subtotal(order), order.coupon)
    shipping = FREE_SHIPPING_FEE if subtotal >= FREE_SHIP_THRESHOLD else SHIPPING_FEE
    tax = subtotal * TAX_RATE
    return round(subtotal + tax + shipping, 2)


def cancel_order(order):
    if order.status in ("new", "paid"):
        order.status = "cancelled"
        return True
    return False


def find_orders_by_customer(orders, name):
    target = name.lower()
    return [order for order in orders if target == order.customer.lower()]


def paginate(items, page, size):
    if page < 1 or size < 1:
        raise ValueError("page và size phải >= 1")
    start = (page - 1) * size
    return items[start:start + size]


def average_order_value(orders):
    if not orders:
        return 0

    total = sum(calc_total(order) for order in orders)
    return round(total / len(orders), 2)


def total_revenue(orders):
    revenue = sum(calc_total(order) for order in orders if order.status != "cancelled")
    return round(revenue, 2)


def load_orders(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    return [
        Order(entry["id"], entry["customer"], entry.get("items", []), entry.get("coupon"))
        for entry in data
    ]


def invoice_text(order):
    lines = [
        f"Đơn hàng #{order.id}",
        f"Khách: {order.customer}",
        *(f"{item['name']} x{item['qty']} = {item['price'] * item['qty']}" for item in order.items),
    ]
    if order.coupon:
        lines.append(f"Mã giảm giá: {order.coupon}")
    lines.append(f"Tổng: {calc_total(order)}")
    return "\n".join(lines)
