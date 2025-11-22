from order import Order

class Customer:
    def __init__(self, name):
        self.name = name   # will use the setter to validate

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string.")
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters.")
        self._name = value

    # -----------------------------
    # RELATIONSHIP METHODS
    # -----------------------------
    def orders(self):
        """Return all orders belonging to this customer."""
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        """Return unique coffees this customer has ordered."""
        return list({order.coffee for order in self.orders()})

    # -----------------------------
    # ASSOCIATION METHOD
    # -----------------------------
    def create_order(self, coffee, price):
        """Customer creates a new order."""
        return Order(self, coffee, price)

    # -----------------------------
    # CLASS METHOD (most aficionado)
    # -----------------------------
    @classmethod
    def most_aficionado(cls, coffee):
        """Return customer who spent the most on this coffee."""
        # filter orders for that coffee
        coffee_orders = [order for order in Order.all if order.coffee is coffee]

        if not coffee_orders:
            return None

        # calculate spending per customer
        spending = {}
        for order in coffee_orders:
            spending.setdefault(order.customer, 0)
            spending[order.customer] += order.price

        # return customer with max total spending
        return max(spending, key=spending.get)
