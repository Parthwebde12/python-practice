"""Topic 04: Object-Oriented Programming (OOP) — beginner-friendly examples."""

from dataclasses import dataclass

print("=== 1. A Simple Class ===")


class BankAccount:
    def __init__(self, owner, balance=0):
        # `self` refers to the specific object being created
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"  Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("  Not enough balance!")
            return
        self.balance -= amount
        print(f"  Withdrew {amount}. New balance: {self.balance}")

    def __str__(self):
        # Controls what print(account) displays
        return f"BankAccount(owner={self.owner}, balance={self.balance})"


account = BankAccount("Asha", 100)
print(account)
account.deposit(50)
account.withdraw(30)
account.withdraw(500)


print("\n=== 2. Inheritance (reusing code from a parent class) ===")


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."


class Dog(Animal):
    # Override the parent's speak() method
    def speak(self):
        return f"{self.name} says: Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"


for pet in [Dog("Bruno"), Cat("Luna")]:
    print(" ", pet.speak())


print("\n=== 3. Dataclass (less boilerplate for data objects) ===")


@dataclass
class Book:
    title: str
    author: str
    pages: int


b1 = Book("Python Crash Course", "Eric Matthes", 544)
b2 = Book("Python Crash Course", "Eric Matthes", 544)
print(" ", b1)            # nice automatic print format
print("  b1 == b2:", b1 == b2)  # automatic value comparison!


print("\n=== 4. @classmethod & @staticmethod ===")


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @classmethod
    def from_string(cls, text):
        # Alternative way to build a User from "name,email"
        name, email = text.split(",")
        return cls(name.strip(), email.strip())

    @staticmethod
    def is_valid_email(email):
        # Helper function that does not need `self` or `cls`
        return "@" in email


u = User.from_string("Riya, riya@example.com")
print(f"  User: {u.name} | {u.email}")
print("  Valid email?:", User.is_valid_email(u.email))
