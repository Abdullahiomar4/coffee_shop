import pytest
from coffee import Coffee
from customer import Customer
import order

def setup_function():
    # Clear previous data
    Customer.all.clear()
    Coffee.all.clear()
    order.Order.all.clear()

def test_coffee_name_validation():
    with pytest.raises(TypeError):
        Coffee(123)  # Not a string
    with pytest.raises(ValueError):
        Coffee("aa")  # Less than 3 chars

def test_orders_and_customers():
    c1 = Customer("Alice")
    c2 = Customer("Bob")
    cof = Coffee("Mocha")
    o1 = c1.create_order(cof, 4.0)
    o2 = c2.create_order(cof, 5.0)
    # Test orders
    assert o1 in cof.orders()
    assert o2 in cof.orders()
    # Test unique customers
    customers = cof.customers()
    assert c1 in customers
    assert c2 in customers

def test_num_orders_and_average_price():
    c1 = Customer("Alice")
    c2 = Customer("Bob")
    cof = Coffee("Cappuccino")
    c1.create_order(cof, 3.0)
    c2.create_order(cof, 5.0)
    assert cof.num_orders() == 2
    assert cof.average_price() == 4.0
