from lib.customer import Customer
from lib.coffee import Coffee

def run_demo():
    c = Customer("Alice")
    latte = Coffee("Latte")
    c.create_order(latte, 3.5)

    print("Orders by Alice:", c.orders())
    print("Coffees Alice ordered:", c.coffees())
    print("Orders for Latte:", latte.orders())
    print("Average Latte price:", latte.average_price())

if __name__ == "__main__":
    run_demo()
