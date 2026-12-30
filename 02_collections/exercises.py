"""Topic 02 exercises."""


def word_frequency(words: list[str]) -> dict[str, int]:
    """Return a dict mapping each lowercase word to its count."""
    freq: dict[str, int] = {}
    for word in words:
        key = word.lower()
        freq[key] = freq.get(key, 0) + 1
    return freq


def unique_in_order(items: list[str]) -> list[str]:
    """Remove duplicates while preserving first-seen order."""
    seen: set[str] = set()
    result: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


if __name__ == "__main__":
    assert word_frequency(["AI", "python", "ai", "sql"]) == {"ai": 2, "python": 1, "sql": 1}
    assert unique_in_order(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
    print("All Topic 02 exercise checks passed!")
