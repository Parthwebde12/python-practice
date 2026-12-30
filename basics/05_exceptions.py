"""05 - Exceptions: try/except/else/finally, custom errors & chaining."""


class NegativeAgeError(Exception):
    """Custom exception for invalid negative ages."""


print("=== 1. try / except / else / finally ===")


def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  Error: Cannot divide by zero!")
        return None
    else:
        # Runs ONLY if no exception occurred
        print(f"  Success: {a} / {b} = {result}")
        return result
    finally:
        # Always runs (good for cleanup)
        print("  (finished divide)")


divide(10, 2)
divide(10, 0)

print("\n=== 2. Multiple Specific Exceptions ===")


def parse_at_index(items, index):
    try:
        return int(items[index])
    except IndexError:
        print(f"  Index {index} is out of range")
    except ValueError:
        print(f"  '{items[index]}' is not a number")
    return None


data = ["42", "abc"]
print("  index 0:", parse_at_index(data, 0))
print("  index 1:", parse_at_index(data, 1))
print("  index 5:", parse_at_index(data, 5))

print("\n=== 3. Custom Exception & Exception Chaining ===")
try:
    age = -3
    if age < 0:
        raise NegativeAgeError(f"Age cannot be negative: {age}")
except NegativeAgeError as err:
    print("  Caught custom error:", err)

try:
    try:
        int("xyz")
    except ValueError as err:
        raise RuntimeError("Invalid port config") from err
except RuntimeError as outer:
    print("  Outer:", outer, "| Original cause:", repr(outer.__cause__))
