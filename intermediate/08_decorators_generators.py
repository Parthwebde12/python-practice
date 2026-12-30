"""08 - Decorators, Generators & Iterators."""

import functools
import time

print("=== 1. Decorator (adds behavior without editing the function) ===")


def timer(func):
    # @functools.wraps preserves the original function name and docstring
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  {func.__name__} took {elapsed_ms:.2f}ms")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


print("  sum:", slow_sum(100_000))

print("\n=== 2. Generator (yield produces one item at a time, saves memory) ===")


def countdown(start):
    while start > 0:
        yield start
        start -= 1


for num in countdown(3):
    print("  yielded:", num)

print("\n=== 3. Iterator (manual next() calls) ===")
it = iter(["first", "second", "third"])
print(" ", next(it), "->", next(it), "->", next(it))
