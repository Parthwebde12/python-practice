"""01 - Fundamentals: variables, types, casting, == vs is, mutability, truthiness."""

import math

print("=== 1. Basic Data Types ===")
age = 25              # int (whole number)
price = 99.50         # float (decimal)
name = "Asha"         # str (text)
is_active = True      # bool (True / False)
nothing = None        # NoneType (no value yet)

for label, val in [("age", age), ("price", price), ("name", name), ("is_active", is_active), ("nothing", nothing)]:
    print(f"  {label:<10} = {val!r:<10} (type: {type(val).__name__})")

print("\n=== 2. Type Conversion & f-Strings ===")
# Python won't silently add text and numbers ("5" + 5 raises TypeError)
print("  int('5') + 5 =", int("5") + 5)
print(f"  {name} is {age} years old, price=${price:.2f}")

print("\n=== 3. Equality (==) vs Identity (is) ===")
# `==` compares values; `is` compares whether both point to the exact same object
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print("  a == b :", a == b)          # True (same content)
print("  a is b :", a is b)          # False (two separate lists)
print("  a is c :", a is c)          # True (same list in memory)
print("  nothing is None:", nothing is None)  # always use `is None`

print("\n=== 4. Mutable vs Immutable ===")
# Immutable (str, int, tuple): changing creates a new object
word = "hi"
word_copy = word
word += "!"
print("  Strings:", word, "|", word_copy)  # word_copy stays "hi"

# Mutable (list, dict, set): changing affects every reference to it
items = [1, 2]
alias = items
alias.append(3)
print("  Lists  :", items, "|", alias)     # both are [1, 2, 3]

print("\n=== 5. Float Quirk & Truthiness ===")
print("  0.1 + 0.2 == 0.3          :", (0.1 + 0.2) == 0.3)
print("  math.isclose(0.1+0.2, 0.3):", math.isclose(0.1 + 0.2, 0.3))
print("  Falsy examples :", [bool(x) for x in (0, "", [], {}, None)])
print("  bool('False')  :", bool("False"))  # True (non-empty string!)
