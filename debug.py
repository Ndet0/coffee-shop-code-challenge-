from customer import Customer
from coffee import Coffee
from order import Order

# Create objects
c1 = Customer("Festus")
c2 = Customer("Jackal")

coffee1 = Coffee("Espresso")
coffee2 = Coffee("Latte")

# Create orders
c1.create_order(coffee1, 5)
c1.create_order(coffee1, 6)
c2.create_order(coffee1, 4)

# Show relationships
print("C1 orders:", c1.orders())
print("C1 coffees:", c1.coffees())

print("Espresso orders:", coffee1.orders())
print("Espresso avg price:", coffee1.average_price())

print("Most aficionado:", Customer.most_aficionado(coffee1).name)
