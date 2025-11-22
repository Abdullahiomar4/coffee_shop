class Coffee:
    """Coffee with name validation and aggregate/association methods."""
    all = []

    def __init__(self, name: str):
        self.name = name
        Coffee.all.append(self)

    # -----------------------------
    # name property
    # -----------------------------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Coffee name must be a string")
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Coffee name must be at least 3 characters")
        self._name = value

    # -----------------------------
    # orders that include this coffee
    # -----------------------------
    def orders(self):
        from order import Order
        return [order for order in Order.all if order.coffee is self]

    # unique customers who ordered this coffee
    def customers(self):
        return list({order.customer for order in self.orders()})

    # -----------------------------
    # aggregate methods
    # -----------------------------
    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        orders = self.orders()
        if not orders:
            return 0.0
        total = sum(o.price for o in orders)
        return total / len(orders)
