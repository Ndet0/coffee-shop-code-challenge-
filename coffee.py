from order import Order

class Coffee:
    def __init__(self, name):
        self.name = name   # use setter

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string.")
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters long.")
        self._name = value

    # -----------------------------
    # RELATIONSHIP METHODS
    # -----------------------------
    def orders(self):
        """Return all orders for this coffee."""
        return [order for order in Order.all if order.coffee is self]

    def customers(self):
        """Return unique customers who ordered this coffee."""
        return list({order.customer for order in self.orders()})

    # -----------------------------
    # AGGREGATES
    # -----------------------------
    def num_orders(self):
        """Total number of orders for this coffee."""
        return len(self.orders())

    def average_price(self):
        """Average price for this coffee. Returns None if no orders."""
        orders = self.orders()
        if not orders:
            return None
        return sum(order.price for order in orders) / len(orders)
