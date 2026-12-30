"""04 - OOP: classes, inheritance, dataclasses, classmethod & staticmethod."""

from dataclasses import dataclass

print("=== 1. Basic Class ===")


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("  Not enough balance!")
            return
        self.balance -= amount

    def __str__(self):
        return f"BankAccount(owner={self.owner}, balance={self.balance})"


acct = BankAccount("Asha", 100)
acct.deposit(50)
acct.withdraw(30)
print(" ", acct)

print("\n=== 2. Inheritance & Method Overriding ===")


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"


class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"


for pet in (Dog("Bruno"), Cat("Luna")):
    print(" ", pet.speak())

print("\n=== 3. Dataclass (auto __init__, __repr__, __eq__) ===")


@dataclass
class Book:
    title: str
    pages: int


b1 = Book("Python Basics", 200)
b2 = Book("Python Basics", 200)
print(" ", b1, "| b1 == b2:", b1 == b2)

print("\n=== 4. @classmethod & @staticmethod ===")


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @classmethod
    def from_csv(cls, line):
        name, email = line.split(",")
        return cls(name.strip(), email.strip())

    @staticmethod
    def is_valid_email(email):
        return "@" in email


u = User.from_csv("Riya, riya@example.com")
print(f"  {u.name} | valid email: {User.is_valid_email(u.email)}")
