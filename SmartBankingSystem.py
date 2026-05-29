# Base Class
class BankAccount:
    
    # Constructor
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        
        # Encapsulation (Private Variable)
        self.__balance = balance

    # Deposit Method
    def deposit(self, amount):
        self.__balance += amount
        print(f"₹{amount} deposited successfully.")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient Balance!")

    # Method to Access Private Balance
    def get_balance(self):
        return self.__balance

    # Polymorphism Method
    def calculate_interest(self):
        pass


# Child Class 1
class SavingsAccount(BankAccount):

    # Overriding Method (Polymorphism)
    def calculate_interest(self):
        interest = self.get_balance() * 0.05
        print(f"Savings Account Interest = ₹{interest}")


# Child Class 2
class CurrentAccount(BankAccount):

    # Overriding Method (Polymorphism)
    def calculate_interest(self):
        interest = self.get_balance() * 0.02
        print(f"Current Account Interest = ₹{interest}")


# Creating Objects
s1 = SavingsAccount("Arjun", 10000)
c1 = CurrentAccount("Rahul", 20000)

# Savings Account Operations
print("----- Savings Account -----")
s1.deposit(2000)
s1.withdraw(3000)
print("Balance =", s1.get_balance())
s1.calculate_interest()

print()

# Current Account Operations
print("----- Current Account -----")
c1.deposit(5000)
c1.withdraw(4000)
print("Balance =", c1.get_balance())
c1.calculate_interest()