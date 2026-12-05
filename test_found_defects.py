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