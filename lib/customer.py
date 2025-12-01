"""
customer.py
Defines the Customer class with validation and helper methods.
"""

from __future__ import annotations
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from lib.order import Order
    from lib.coffee import Coffee


class Customer:
    # store all customers
    _all_customers: List["Customer"] = []

    def __init__(self, name: str):
        self._name = None
        self.name = name  # validated by property
        Customer._all_customers.append(self)

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string.")
        value = value.strip()
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters.")
        self._name = value

    # -------------------------
    # RELATIONSHIP METHODS
    # -------------------------
    def orders(self) -> List[Order]:
        """Return all orders made by this customer."""
        from lib.order import Order
        return [o for o in Order._all_orders if o.customer is self]

    def coffees(self) -> List["Coffee"]:
        """Return all unique coffees this customer has ordered."""
        from lib.coffee import Coffee
        unique = []
        for order in self.orders():
            if order.coffee not in unique:
                unique.append(order.coffee)
        return unique

  
    def create_order(self, coffee: Coffee, price: float) -> Order:
        from lib.coffee import Coffee
        from lib.order import Order
        if not isinstance(coffee, Coffee):
            raise TypeError("create_order requires a Coffee instance.")
        return Order(self, coffee, price)

 
    @classmethod
    def most_aficionado(cls, coffee: "Coffee") -> Optional["Customer"]:
        from lib.coffee import Coffee
        from lib.order import Order
        if not isinstance(coffee, Coffee):
            raise TypeError("most_aficionado requires a Coffee instance.")

        totals = {}
        for order in Order._all_orders:
            if order.coffee is coffee:
                totals.setdefault(order.customer, 0)
                totals[order.customer] += order.price

        if not totals:
            return None

        return max(totals.items(), key=lambda item: item[1])[0]

    def __repr__(self):
        return f"Customer({self.name!r})"
