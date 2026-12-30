"""05 - Exceptions: try/except/else/finally and custom errors."""


class NegativeAgeError(Exception):
    pass


def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return None
    else:
        return result
    finally:
        print("  (done)")


print("10 / 2 =", divide(10, 2))
print("10 / 0 =", divide(10, 0))

# Custom exception
try:
    age = -3
    if age < 0:
        raise NegativeAgeError(f"Invalid age: {age}")
except NegativeAgeError as err:
    print("Caught:", err)
