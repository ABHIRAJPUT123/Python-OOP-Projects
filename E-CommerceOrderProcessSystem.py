# Base Class
class Order:

    # Constructor
    def __init__(self, customer_name, amount):
        self.customer_name = customer_name

        # Encapsulation (Private Variable)
        self.__amount = amount

    # Getter Method
    def get_amount(self):
        return self.__amount

    # Invoice Method
    def generate_invoice(self):
        print("Customer Name =", self.customer_name)
        print("Order Amount = ₹", self.__amount)

    # Polymorphism Method
    def calculate_shipping(self):
        pass


# Child Class 1
class RegularOrder(Order):

    # Method Overriding
    def calculate_shipping(self):
        shipping = 100
        print("Regular Order Shipping = ₹", shipping)


# Child Class 2
class PrimeOrder(Order):

    # Method Overriding
    def calculate_shipping(self):
        shipping = 50
        print("Prime Order Shipping = ₹", shipping)


# Child Class 3
class InternationalOrder(Order):

    # Method Overriding
    def calculate_shipping(self):
        shipping = 500
        print("International Order Shipping = ₹", shipping)


# Creating Objects
r1 = RegularOrder("Arjun", 2000)
p1 = PrimeOrder("Rahul", 5000)
i1 = InternationalOrder("Aman", 10000)

# Regular Order
print("----- Regular Order -----")
r1.generate_invoice()
r1.calculate_shipping()

print()

# Prime Order
print("----- Prime Order -----")
p1.generate_invoice()
p1.calculate_shipping()

print()

# International Order
print("----- International Order -----")
i1.generate_invoice()
i1.calculate_shipping()