"""04 - OOP: classes, inheritance, and dataclasses."""

from dataclasses import dataclass


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def __str__(self):
        return f"{self.owner}: ${self.balance}"


acct = BankAccount("Asha", 100)
acct.deposit(50)
print(acct)


# Inheritance
class Animal:
    def speak(self):
        return "..."


class Dog(Animal):
    def speak(self):
        return "Woof!"


print("Dog says:", Dog().speak())


# Dataclass (auto-creates __init__, __repr__, __eq__)
@dataclass
class Book:
    title: str
    pages: int


print(Book("Python Basics", 200))
