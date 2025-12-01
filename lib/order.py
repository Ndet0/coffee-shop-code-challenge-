"""
order.py
Defines the Order class: connects a Customer and Coffee with a price.
"""

from __future__ import annotations
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from lib.customer import Customer
    from lib.coffee import Coffee


class Order:
    _all_orders: List["Order"] = []

    def __init__(self, customer: Customer, coffee: Coffee, price: float):
        from lib.customer import Customer
        from lib.coffee import Coffee
       
        if not isinstance(customer, Customer):
            raise TypeError("customer must be a Customer instance.")
        if not isinstance(coffee, Coffee):
            raise TypeError("coffee must be a Coffee instance.")

     
        if not isinstance(price, (int, float)):
            raise TypeError("price must be a number.")
        price = float(price)
        if not (1.0 <= price <= 10.0):
            raise ValueError("price must be between 1.0 and 10.0.")

        self._customer = customer
        self._coffee = coffee
        self._price = price

        Order._all_orders.append(self)

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def coffee(self) -> Coffee:
        return self._coffee

    @property
    def price(self) -> float:
        return self._price

    def __repr__(self):
        return (
            f"Order(customer={self.customer.name!r}, "
            f"coffee={self.coffee.name!r}, price={self.price})"
        )
