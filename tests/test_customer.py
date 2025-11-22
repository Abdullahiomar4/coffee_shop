import pytest
from customer import Customer
from coffee import Coffee
import order

def setup_function():
    # Clear previous data
    Customer.all.clear()
    Coffee.all.clear()
    order.Order.all.clear()

def test_customer_name_validation():
    with pytest.raises(TypeError):
        Customer(123)  # Not a string
    with pytest.raises(ValueError):
        Customer("")  # Too short
    with pytest.raises(ValueError):
        Customer("a"*16)  # Too long

def test_create_order_and_relationships():
    c = Customer("Ali")
    cof = Coffee("Espresso")
    o = c.create_order(cof, 3.5)
    # Check order exists in customer.orders
    assert o in c.orders()
    # Check order exists in coffee.orders
    assert o in cof.orders()
    # Check coffee is in customer.coffees
    assert cof in c.coffees()

def test_most_aficionado():
    c1 = Customer("A")
    c2 = Customer("B")
    cof = Coffee("Latte")
    c1.create_order(cof, 5.0)
    c1.create_order(cof, 2.0)
    c2.create_order(cof, 3.0)
    assert Customer.most_aficionado(cof) == c1
