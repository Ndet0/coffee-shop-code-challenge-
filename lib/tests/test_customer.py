import pytest
from ..customer import Customer
from ..coffee import Coffee
from ..order import Order




def test_customer_name_validation():
    with pytest.raises(ValueError):
        Customer("")  # too short
    with pytest.raises(ValueError):
        Customer("a" * 16)  # too long
    with pytest.raises(TypeError):
        Customer(5)  # not a string


def test_customer_orders_and_coffees():
    c = Customer("Alice")
    latte = Coffee("Latte")
    order = c.create_order(latte, 3.5)

    assert order in c.orders()
    assert latte in c.coffees()


def test_most_aficionado():
    c1 = Customer("Bob")
    c2 = Customer("Carl")
    espresso = Coffee("Espresso")

    c1.create_order(espresso, 4.0)
    c2.create_order(espresso, 6.0)

    assert Customer.most_aficionado(espresso) == c2
