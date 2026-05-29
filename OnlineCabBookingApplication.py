# Base Class
class Ride:

    # Constructor
    def __init__(self, customer_name):
        self.customer_name = customer_name

    # Method for Booking Ride
    def book_ride(self):
        print(f"Ride booked for {self.customer_name}")

    # Polymorphism Method
    def calculate_fare(self, distance):
        pass


# Child Class 1
class BikeRide(Ride):

    # Method Overriding
    def calculate_fare(self, distance):
        fare = distance * 5
        print(f"Bike Ride Fare = ₹{fare}")


# Child Class 2
class AutoRide(Ride):

    # Method Overriding
    def calculate_fare(self, distance):
        fare = distance * 10
        print(f"Auto Ride Fare = ₹{fare}")


# Child Class 3
class CabRide(Ride):

    # Method Overriding
    def calculate_fare(self, distance):
        fare = distance * 15
        print(f"Cab Ride Fare = ₹{fare}")


# Creating Objects
b1 = BikeRide("Arjun")
a1 = AutoRide("Rahul")
c1 = CabRide("Aman")

# Bike Ride
print("----- Bike Ride -----")
b1.book_ride()
b1.calculate_fare(10)

print()

# Auto Ride
print("----- Auto Ride -----")
a1.book_ride()
a1.calculate_fare(10)

print()

# Cab Ride
print("----- Cab Ride -----")
c1.book_ride()
c1.calculate_fare(10)