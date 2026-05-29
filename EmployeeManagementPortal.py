# Base Class
class Person:

    # Constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Child Class (Inheritance)
class Employee(Person):

    # Constructor
    def __init__(self, name, age, emp_id, salary):

        # Calling Parent Constructor
        super().__init__(name, age)

        self.emp_id = emp_id

        # Encapsulation (Private Variable)
        self.__salary = salary

    # Method to Access Private Salary
    def get_salary(self):
        return self.__salary

    # Method to Show Employee Details
    def view_details(self):
        print("Name =", self.name)
        print("Age =", self.age)
        print("Employee ID =", self.emp_id)
        print("Salary =", self.__salary)


# Multilevel Inheritance
class Manager(Employee):

    # Approve Leave Method
    def approve_leaves(self):
        print("Leaves Approved Successfully")

    # Calculate Yearly Bonus
    def calculate_bonus(self):
        bonus = self.get_salary() * 0.20
        print("Yearly Bonus =", bonus)


# Creating Object
m1 = Manager("Arjun", 21, 101, 50000)

# Viewing Details
print("----- Employee Details -----")
m1.view_details()

print()

# Approving Leaves
m1.approve_leaves()

print()

# Calculating Bonus
m1.calculate_bonus()