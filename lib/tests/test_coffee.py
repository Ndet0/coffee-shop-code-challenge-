import pytest
from ..customer import Customer
from ..coffee import Coffee



def test_coffee_name_validation():
    with pytest.raises(ValueError):
        Coffee("ab")  # too short
    with pytest.raises(TypeError):
        Coffee(123)  # not a string


def test_coffee_relationships_and_aggregates():
    c1 = Customer("Mike")
    c2 = Customer("John")
    mocha = Coffee("Mocha")

    c1.create_order(mocha, 3.0)
    c2.create_order(mocha, 5.0)

    assert mocha.num_orders() == 2
    assert mocha.average_price() == 4.0
    assert c1 in mocha.customers()
    assert c2 in mocha.customers()
