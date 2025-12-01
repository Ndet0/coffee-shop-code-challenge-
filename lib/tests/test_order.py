import pytest
from ..customer import Customer
from ..coffee import Coffee
from ..order import Order


def test_order_requires_correct_types():
    c = Customer("Liam")
    cf = Coffee("Americano")

    with pytest.raises(TypeError):
        Order("bad", cf, 3)  # customer must be Customer instance
    with pytest.raises(TypeError):
        Order(c, "wrong", 3)  # coffee must be Coffee instance


def test_price_validation():
    c = Customer("Ana")
    cf = Coffee("Cappuccino")

    with pytest.raises(ValueError):
        Order(c, cf, 0.5)  # too low
    with pytest.raises(ValueError):
        Order(c, cf, 15.0)  # too high
    with pytest.raises(TypeError):
        Order(c, cf, "five")  # not a number


def test_order_creation():
    c = Customer("Ana")
    cf = Coffee("Cappuccino")

    order = Order(c, cf, 5.0)

    assert order.customer == c
    assert order.coffee == cf
    assert order.price == 5.0
