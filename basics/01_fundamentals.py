"""01 - Fundamentals: variables, types, == vs is, mutable vs immutable."""

# Basic types
age = 25              # int
price = 99.50         # float
name = "Asha"         # str
is_active = True      # bool
nothing = None        # NoneType

print(f"{name} is {age}, price=${price:.2f}, active={is_active}")

# Converting types ("5" + 5 would raise TypeError)
print("int('5') + 5 =", int("5") + 5)

# == checks value, `is` checks if same object in memory
a = [1, 2]
b = [1, 2]
print("a == b:", a == b, "| a is b:", a is b)
print("nothing is None:", nothing is None)

# Mutable (list) vs Immutable (str)
word = "hi"
copy_word = word
word += "!"
print("Strings:", word, "|", copy_word)  # copy_word stays "hi"

items = [1, 2]
alias = items
alias.append(3)
print("Lists:", items, "|", alias)       # both are [1, 2, 3]
