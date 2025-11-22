class Customer:
    """Customer with name validation and association methods."""
    all = []

    def __init__(self, name: str):
        self.name = name
        Customer.all.append(self)

    # ----------------------
    # name property
    # ----------------------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Customer name must be a string")
        value = value.strip()
        if not (1 <= len(value) <= 15):
            raise ValueError("Customer name must be between 1 and 15 characters")
        self._name = value

    # ----------------------
    # relationship methods
    # ----------------------
    def orders(self):
        from order import Order
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    # ----------------------
    # association method
    # ----------------------
    def create_order(self, coffee, price):
        from order import Order
        return Order(self, coffee, price)

    # ----------------------
    # class method
    # ----------------------
    @classmethod
    def most_aficionado(cls, coffee):
        from order import Order
        coffee_orders = [o for o in Order.all if o.coffee is coffee]

        if not coffee_orders:
            return None

        spent = {}
        for o in coffee_orders:
            spent[o.customer] = spent.get(o.customer, 0) + o.price

        return max(spent, key=spent.get)
