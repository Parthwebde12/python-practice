"""Topic 03: Functions, Lambda, *args & **kwargs — beginner-friendly examples."""

print("=== 1. Basic Function & Return Value ===")


def greet(name, greeting="Hello"):
    """Return a friendly greeting. `greeting` has a default value."""
    return f"{greeting}, {name}!"


print(greet("Asha"))              # uses default greeting
print(greet("Kabir", "Welcome"))  # overrides default


print("\n=== 2. The Mutable Default Argument Mistake ===")


def add_item_buggy(item, items=[]):  # BAD: same list is reused every call!
    items.append(item)
    return items


def add_item_safe(item, items=None):  # GOOD: create a new list each time
    if items is None:
        items = []
    items.append(item)
    return items


print("buggy 1:", add_item_buggy("apple"))
print("buggy 2:", add_item_buggy("banana"))  # accidentally keeps "apple"!

print("safe 1 :", add_item_safe("apple"))
print("safe 2 :", add_item_safe("banana"))   # clean list!


print("\n=== 3. *args (many positional values) ===")


def add_all(*numbers):
    """Accept any number of values; Python packs them into a tuple."""
    return sum(numbers)


print("add_all(1, 2, 3):", add_all(1, 2, 3))
print("add_all(10, 20, 30, 40):", add_all(10, 20, 30, 40))


print("\n=== 4. **kwargs (many named values) ===")


def print_profile(**info):
    """Accept any key=value pairs; Python packs them into a dict."""
    for key, value in info.items():
        print(f"  {key}: {value}")


print_profile(name="Meera", role="Developer", city="Pune")


print("\n=== 5. Lambda (short one-line function) ===")
students = [
    {"name": "Riya", "marks": 88},
    {"name": "Dev", "marks": 72},
    {"name": "Kabir", "marks": 95},
]
# Sort students from highest marks to lowest marks
ranked = sorted(students, key=lambda s: s["marks"], reverse=True)
for s in ranked:
    print(f"  {s['name']}: {s['marks']}")


print("\n=== 6. Closure (a function that remembers a value) ===")


def make_multiplier(times):
    def multiply(number):
        return number * times
    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print("double(5):", double(5))
print("triple(5):", triple(5))
