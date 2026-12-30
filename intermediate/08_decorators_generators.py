"""08 - Decorators, Generators & Iterators."""

import functools


# Decorator wraps a function to add extra behavior
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        return func(*args, **kwargs)
    return wrapper


@log_call
def say_hi(name):
    print(f"Hi, {name}!")


say_hi("Asha")


# Generator yields one value at a time (saves memory)
def count_up(n):
    for i in range(1, n + 1):
        yield i


print("Generator:", list(count_up(3)))

# Iterator: next() pulls one item at a time
it = iter(["first", "second"])
print("Iterator:", next(it), next(it))
