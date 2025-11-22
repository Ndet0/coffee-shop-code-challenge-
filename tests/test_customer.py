import pytest
from coffee_shop_code_challenge.customer import Customer
from coffee_shop_code_challenge.coffee import Coffee
from coffee_shop_code_challenge.order import Order


def test_customer_name_validation():
    with pytest.raises(ValueError):
        Customer("")         # too short

    with pytest.raises(ValueError):
        Customer("abcdefghijklmnop")  # too long (16 chars)

    c = Customer("Festus")
    assert c.name == "Festus"

def test_customer_orders_and_coffees():
    c = Customer("Jack")
    coffee1 = Coffee("Latte")
    coffee2 = Coffee("Mocha")

    o1 = c.create_order(coffee1, 5.0)
    o2 = c.create_order(coffee2, 6.0)
    o3 = c.create_order(coffee1, 4.0)

    assert len(c.orders()) == 3
    assert coffee1 in c.coffees()
    assert coffee2 in c.coffees()

def test_most_aficionado():
    c1 = Customer("A")
    c2 = Customer("B")
    coffee = Coffee("Espresso")

    Order(c1, coffee, 5)
    Order(c1, coffee, 5)
    Order(c2, coffee, 3)

    assert Customer.most_aficionado(coffee) == c1
