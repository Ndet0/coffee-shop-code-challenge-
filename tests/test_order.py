import pytest
from coffee_shop_code_challenge.order import Order
from coffee_shop_code_challenge.customer import Customer
from coffee_shop_code_challenge.coffee import Coffee

def test_order_validation():
    c = Customer("John")
    coffee = Coffee("Cappuccino")

    o = Order(c, coffee, 5.0)

    assert o.customer == c
    assert o.coffee == coffee
    assert o.price == 5.0

def test_price_invalid():
    c = Customer("John")
    coffee = Coffee("Latte")

    with pytest.raises(ValueError):
        Order(c, coffee, 0.5)    # too low

    with pytest.raises(ValueError):
        Order(c, coffee, 50)     # too high
