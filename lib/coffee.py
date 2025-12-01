"""
coffee.py
Defines the Coffee class with validation and helper methods.
"""

from __future__ import annotations
from typing import List, Optional
from lib.order import Order
from lib.customer import Customer


class Coffee:
    _all_coffees: List["Coffee"] = []

    def __init__(self, name: str):
        self._name = None
        self.name = name
        Coffee._all_coffees.append(self)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string.")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters long.")
        self._name = value

    def orders(self) -> List["Order"]:
        from lib.order import Order
        return [o for o in Order._all_orders if o.coffee is self]

    def customers(self) -> List[Customer]:
        unique = []
        for order in self.orders():
            if order.customer not in unique:
                unique.append(order.customer)
        return unique

    def num_orders(self) -> int:
        return len(self.orders())

    def average_price(self) -> Optional[float]:
        orders = self.orders()
        if not orders:
            return None
        return sum(o.price for o in orders) / len(orders)

    def __repr__(self):
        return f"Coffee({self.name!r})"
