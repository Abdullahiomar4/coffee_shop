from customer import Customer
from coffee import Coffee
from order import Order

c1 = Customer("Haji")
c2 = Customer("Omar")

cof1 = Coffee("Boba")
cof2 = Coffee("Mojitto")

c1.create_order(cof1, 5.0)
c1.create_order(cof2, 6.5)
c2.create_order(cof1, 4.5)

print(cof1.num_orders())
print(cof1.average_price())
print(Customer.most_aficionado(cof1).name)