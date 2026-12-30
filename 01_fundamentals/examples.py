"""Topic 01: Python Fundamentals & Data Types — beginner-friendly examples."""

import math

print("=== 1. Variables & Basic Data Types ===")
age = 25              # int (whole number)
price = 99.50         # float (decimal number)
name = "Asha"         # str (text)
is_logged_in = True   # bool (True or False)
nickname = None       # NoneType (no value yet)

print("age:", age, "| type:", type(age).__name__)
print("price:", price, "| type:", type(price).__name__)
print("name:", name, "| type:", type(name).__name__)
print("is_logged_in:", is_logged_in, "| type:", type(is_logged_in).__name__)
print("nickname:", nickname, "| type:", type(nickname).__name__)


print("\n=== 2. Converting Between Types ===")
# Python does NOT automatically add text and numbers together.
text_number = "5"
real_number = int(text_number)  # convert "5" -> 5
print("int('5') + 5 =", real_number + 5)

# Converting a number to text to join it with a message
print("Age is " + str(age))
# Easier way: f-strings
print(f"{name} is {age} years old and the price is ${price:.2f}")


print("\n=== 3. Equality (==) vs Identity (is) ===")
# `==` asks: "Do they have the same value?"
# `is` asks: "Are they literally the same object in memory?"
box1 = [1, 2, 3]
box2 = [1, 2, 3]
box3 = box1  # box3 points to the exact same list as box1

print("box1 == box2:", box1 == box2)  # True (same items)
print("box1 is box2:", box1 is box2)  # False (two separate lists)
print("box1 is box3:", box1 is box3)  # True (same list)

# Best practice: always check None using `is None`
print("nickname is None:", nickname is None)


print("\n=== 4. Mutable vs Immutable ===")
# Immutable (cannot be changed in place): int, float, str, tuple, bool
word1 = "hello"
word2 = word1
word1 = word1 + " world"  # creates a brand new string
print("word1:", word1)
print("word2:", word2)    # still "hello"

# Mutable (can be changed in place): list, dict, set
cart = ["apple", "banana"]
same_cart = cart
same_cart.append("milk")  # modifies the shared list
print("cart:", cart)          # ["apple", "banana", "milk"]
print("same_cart:", same_cart)


print("\n=== 5. Floating-Point Quirk ===")
print("0.1 + 0.2 =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3:", (0.1 + 0.2) == 0.3)          # False!
print("math.isclose(0.1 + 0.2, 0.3):", math.isclose(0.1 + 0.2, 0.3))  # True


print("\n=== 6. Truthy and Falsy Values ===")
# These are considered False in an `if` statement:
# 0, 0.0, "", [], {}, set(), (), None, False
print("bool(0):", bool(0))
print("bool(''):", bool(""))
print("bool([]):", bool([]))
print("bool('hi'):", bool("hi"))
print("bool([1]):", bool([1]))
print("bool('False'):", bool("False"))  # True because the string is NOT empty!
