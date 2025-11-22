import pytest
from coffee_shop_code_challenge.coffee import Coffee
from coffee_shop_code_challenge.customer import Customer
from coffee_shop_code_challenge.order import Order

def test_coffee_name_validation():
    with pytest.raises(ValueError):
        Coffee("A")   # too short

    c = Coffee("Latte")
    assert c.name == "Latte"

def test_orders_and_customers():
    c1 = Customer("Jack")
    c2 = Customer("Mary")
    coffee = Coffee("Mocha")

    o1 = Order(c1, coffee, 4.5)
    o2 = Order(c2, coffee, 5.5)

    assert len(coffee.orders()) == 2
    assert c1 in coffee.customers()
    assert c2 in coffee.customers()

def test_num_orders_and_avg_price():
    cust = Customer("Test")
    coffee = Coffee("Americano")

    Order(cust, coffee, 4)
    Order(cust, coffee, 6)

    assert coffee.num_orders() == 2
    assert coffee.average_price() == 5.0
