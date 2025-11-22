Coffee Shop Domain Modeling
Project Overview

This project is a Python application that models a Coffee Shop domain using object-oriented programming principles. The main goal is to practice class design, relationships, and data validation while implementing aggregate and association methods.

The project models three main entities:

Customer: A person who can place orders.

Coffee: A type of coffee available in the shop.

Order: Represents a purchase of a coffee by a customer at a specific price.

The relationship between these entities is:

A Customer can place many Orders.

A Coffee can have many Orders.

An Order belongs to one Customer and one Coffee.

This creates a many-to-many relationship between Customer and Coffee via Order.

Folder Structure
coffee_shop/
│
├── customer.py          # Customer class
├── coffee.py            # Coffee class
├── order.py             # Order class
├── debug.py             # Interactive testing
├── README.md            # Project documentation
└── tests/
    ├── __init__.py      # Makes tests a package
    ├── test_customer.py # Unit tests for Customer
    ├── test_coffee.py   # Unit tests for Coffee
    └── test_order.py    # Unit tests for Order

Features
Customer

Initialize with a name (1–15 characters)

orders(): Returns all orders placed by the customer

coffees(): Returns unique coffees ordered

create_order(coffee, price): Creates a new order

most_aficionado(coffee): Class method to find the customer who spent the most on a given coffee

Coffee

Initialize with a name (at least 3 characters)

orders(): Returns all orders containing this coffee

customers(): Returns unique customers who ordered this coffee

num_orders(): Total number of orders

average_price(): Average price across all orders

Order

Initialize with a customer, coffee, and price (1.0–10.0)

Validates input types and ranges

Establishes relationships with Customer and Coffee

Setup and Installation

Clone the repository or create the project folder:

mkdir coffee_shop
cd coffee_shop


Create a virtual environment and activate it:

pipenv install
pipenv shell


Install testing dependencies:

pipenv install pytest

Running the Project

Interactive testing is provided in debug.py:

python3 debug.py


Expected output example:

Latte num_orders: 3
Latte average_price: 4.17
C1 coffees: ['Latte', 'Mocha']
Most aficionado for Latte: Abdullahi

Running Tests

To run all unit tests:

# From project root
PYTHONPATH=. pytest -v


All tests cover:

Input validation

Object relationships

Aggregate methods (num_orders, average_price, most_aficionado)

Exception Handling

Customer name must be a string (1–15 characters)

Coffee name must be a string (≥3 characters)

Order price must be a float between 1.0 and 10.0

TypeError and ValueError are raised for invalid inputs

Code Quality

PEP 8 compliant

Proper class design with relationships and aggregation

Modular and testable

License

This project is for academic purposes (Week 2 Code Challenge) and not licensed for commercial use.