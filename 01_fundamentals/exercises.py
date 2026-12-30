"""Topic 01 exercises — fill in the TODOs and run to verify."""


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards (ignore case & spaces)."""
    cleaned = "".join(ch.lower() for ch in text if not ch.isspace())
    return cleaned == cleaned[::-1]


def safe_divide(a: float, b: float) -> float | None:
    """Return a / b, or None if b is 0."""
    if b == 0:
        return None
    return a / b


if __name__ == "__main__":
    assert is_palindrome("Race Car") is True
    assert is_palindrome("python") is False
    assert safe_divide(10, 2) == 5.0
    assert safe_divide(10, 0) is None
    print("All Topic 01 exercise checks passed!")
