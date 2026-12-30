"""Topic 05: Exception Handling — beginner-friendly examples."""

print("=== 1. Basic try / except ===")


def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  Error: You cannot divide by zero.")
        return None
    else:
        # Runs ONLY if no error happened inside `try`
        print(f"  Success: {a} / {b} = {result}")
        return result
    finally:
        # ALWAYS runs (good for cleanup like closing files)
        print("  (finished divide call)")


divide(10, 2)
divide(10, 0)


print("\n=== 2. Catching Multiple Specific Exceptions ===")


def get_item_as_int(items, index):
    try:
        return int(items[index])
    except IndexError:
        print(f"  Error: Index {index} is out of range.")
    except ValueError:
        print(f"  Error: '{items[index]}' is not a valid number.")
    return None


sample = ["10", "hello"]
print("  result:", get_item_as_int(sample, 0))  # 10
print("  result:", get_item_as_int(sample, 1))  # ValueError
print("  result:", get_item_as_int(sample, 5))  # IndexError


print("\n=== 3. Custom Exceptions (clearer error messages) ===")


class InvalidAgeError(Exception):
    """Raised when a user's age is negative."""


def register_user(name, age):
    if age < 0:
        raise InvalidAgeError(f"Age cannot be negative: {age}")
    print(f"  Registered {name} (age {age})")


try:
    register_user("Asha", 25)
    register_user("Dev", -3)
except InvalidAgeError as err:
    print("  Caught custom error:", err)


print("\n=== 4. Exception Chaining (`raise ... from err`) ===")


def load_port(text):
    try:
        return int(text)
    except ValueError as err:
        raise RuntimeError(f"Bad port setting: {text!r}") from err


try:
    load_port("abc")
except RuntimeError as err:
    print("  Outer error:", err)
    print("  Original cause:", repr(err.__cause__))
