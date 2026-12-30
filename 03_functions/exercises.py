"""Topic 03 exercises."""


def make_counter(start: int = 0):
    """Return a function that increments and returns a count on each call."""
    count = start

    def next_count() -> int:
        nonlocal count
        count += 1
        return count

    return next_count


def apply_all(value: int, *funcs) -> int:
    """Apply a sequence of functions to value from left to right."""
    result = value
    for fn in funcs:
        result = fn(result)
    return result


if __name__ == "__main__":
    counter = make_counter(10)
    assert counter() == 11
    assert counter() == 12
    assert apply_all(3, lambda x: x + 2, lambda x: x * 4) == 20
    print("All Topic 03 exercise checks passed!")
