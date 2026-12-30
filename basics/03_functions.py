"""03 - Functions: defaults, *args, **kwargs, lambda, closures."""


def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


# Safe default (never use items=[] as a default!)
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


# *args = tuple of extra values, **kwargs = dict of key=value pairs
def show(*args, **kwargs):
    print("args:", args, "| kwargs:", kwargs)


print(greet("Asha"))
print("add_item:", add_item("one"), add_item("two"))
show(1, 2, role="dev")

# Lambda for quick sorting
words = ["python", "ai", "sql"]
print("Sorted by length:", sorted(words, key=lambda w: len(w)))
