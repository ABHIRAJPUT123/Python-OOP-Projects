# Base Class
class Person:

    # Constructor
    def __init__(self, name):
        self.name = name


# Child Class 1
class Student(Person):

    # Constructor
    def __init__(self, name, marks):

        # Calling Parent Class Constructor
        Person.__init__(self, name)

        # Encapsulation (Private Variable)
        self.__marks = marks

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Attendance Method
    def attendance(self):
        print(f"{self.name} attendance marked")

    # Polymorphism Method
    def calculate_performance(self):

        marks = self.get_marks()

        if marks >= 90:
            print("Student Performance = Excellent")

        elif marks >= 75:
            print("Student Performance = Very Good")

        elif marks >= 60:
            print("Student Performance = Good")

        elif marks >= 40:
            print("Student Performance = Average")

        else:
            print("Student Performance = Poor")


# Child Class 2
class Teacher(Person):

    # Constructor
    def __init__(self, name, subject, rating):

        # Calling Parent Class Constructor
        Person.__init__(self, name)

        self.subject = subject
        self.rating = rating

    # Display Role Method
    def display_role(self):
        print(f"{self.name} is a Teacher")

    # Polymorphism Method
    def calculate_performance(self):

        if self.rating >= 9:
            print("Teacher Performance = Excellent")

        elif self.rating >= 7:
            print("Teacher Performance = Very Good")

        elif self.rating >= 5:
            print("Teacher Performance = Good")

        else:
            print("Teacher Performance = Average")


# Multiple Inheritance
class ClassMonitor(Student, Teacher):

    # Constructor
    def __init__(self, name, marks, subject):

        # Calling Student Constructor
        Student.__init__(self, name, marks)

        self.subject = subject

    # Display Role Method
    def display_role(self):
        print(f"{self.name} is Class Monitor")


# Creating Objects
s1 = Student("Arjun", 88)

t1 = Teacher("Rahul", "Math", 8)

m1 = ClassMonitor("Aman", 95, "Science")


# Student Section
print("----- Student -----")
s1.attendance()
s1.calculate_performance()

print()


# Teacher Section
print("----- Teacher -----")
t1.display_role()
t1.calculate_performance()

print()


# Class Monitor Section
print("----- Class Monitor -----")
m1.attendance()
m1.display_role()
m1.calculate_performance()