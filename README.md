# Coffee Shop Code Challenge  
A simple object-oriented Python project modeling **Customers**, **Coffees**, and **Orders**.  
This project follows all instructions from the Week 2 code challenge:  
- initializers  
- properties with validation  
- object relationships  
- aggregate methods  
- class method (`most_aficionado`)  
- exceptions  
- clean, readable code  

---

##  Project Structure

coffee_shop_code_challenge/
├── init.py
├── debug.py
├── domain-model
├── LICENSE
├── Pipfile
├── Pipfile.lock
├── README.md
└── lib/
├── init.py
├── coffee.py
├── customer.py
├── order.py
└── tests/
├── init.py
├── test_coffee.py
├── test_customer.py
└── test_order.py

## How the Logic Works

Customer


Has a name (1–15 characters).

Can create orders using create_order(coffee, price).

Can list:

all their orders: orders()

all unique coffees they've ordered: coffees()

Class method most_aficionado(coffee) returns
the customer who spent the most on a given coffee.



Coffee


Has a name at least 3 characters long.

Can list:

all its orders: orders()

all customers who ordered it: customers()

Has aggregate methods:

num_orders() → count

average_price() → average or None if no orders



Order


Connects:

a Customer

a Coffee

a price between 1.0 and 10.0

Stores all orders inside a class list _all_orders.

 Validations Implemented

Customer name must be a string (1–15 characters).

Coffee name must be a string (≥3 characters).

Order must receive:

Customer instance

Coffee instance

price float/int between 1.0 and 10.0

Invalid values raise:

TypeError

ValueError