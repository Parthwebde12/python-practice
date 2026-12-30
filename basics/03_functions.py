"""03 - Functions: defaults, *args, **kwargs, lambda, closures."""

print("=== 1. Default Arguments ===")


def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(" ", greet("Asha"))
print(" ", greet("Kabir", "Welcome"))

print("\n=== 2. Mutable Default Argument Bug vs Fix ===")


def add_buggy(item, items=[]):  # BAD: same list is reused across calls
    items.append(item)
    return items


def add_safe(item, items=None):  # GOOD: fresh list every time
    if items is None:
        items = []
    items.append(item)
    return items


print("  buggy:", add_buggy("one"), "|", add_buggy("two"))
print("  safe :", add_safe("one"), "|", add_safe("two"))

print("\n=== 3. *args & **kwargs ===")


def show_details(title, *args, **kwargs):
    print(f"  title={title} | args={args} | kwargs={kwargs}")


show_details("Report", 10, 20, 30, author="Asha", draft=False)

print("\n=== 4. Lambda with sorted() ===")
students = [
    {"name": "Riya", "score": 88},
    {"name": "Dev", "score": 72},
    {"name": "Kabir", "score": 95},
]
ranked = sorted(students, key=lambda s: s["score"], reverse=True)
for s in ranked:
    print(f"  {s['name']}: {s['score']}")

print("\n=== 5. Closure (remembers outer variable) ===")


def make_multiplier(times):
    def multiply(value):
        return value * times
    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print("  double(5):", double(5), "| triple(5):", triple(5))
