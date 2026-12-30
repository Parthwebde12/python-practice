"""Topic 05 exercises."""


def parse_positive_int(value: str) -> int:
    """Convert value to a positive int, raising ValueError with a clear message otherwise."""
    try:
        num = int(value)
    except ValueError as err:
        raise ValueError(f"Expected an integer string, got {value!r}") from err
    if num <= 0:
        raise ValueError(f"Expected a positive integer, got {num}")
    return num


if __name__ == "__main__":
    assert parse_positive_int("42") == 42
    for bad in ("abc", "0", "-5"):
        try:
            parse_positive_int(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected ValueError for {bad!r}")
    print("All Topic 05 exercise checks passed!")
