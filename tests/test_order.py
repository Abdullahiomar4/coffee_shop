import pytest
from customer import Customer
from coffee import Coffee
from order import Order
import order as order_module

def setup_function():
    Customer.all.clear()
    Coffee.all.clear()
    order_module.Order.all.clear()

def test_order_price_validation():
    c = Customer("X")
    cof = Coffee("Latte")
    with pytest.raises(TypeError):
        Order(c, cof, "cheap")  # Not a number
    with pytest.raises(ValueError):
        Order(c, cof, 0.5)  # Less than 1.0
    with pytest.raises(ValueError):
        Order(c, cof, 11.0)  # More than 10.0
    # Valid order
    o = Order(c, cof, 2.5)
    assert o.price == 2.5

def test_order_customer_and_coffee_types():
    c = Customer("Y")
    cof = Coffee("Mocha")
    o = Order(c, cof, 4.0)
    # Check instance types
    assert isinstance(o.customer, Customer)
    assert isinstance(o.coffee, Coffee)
