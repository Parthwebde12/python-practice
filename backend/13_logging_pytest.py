"""13 - Logging & Pytest.

Run script: python backend/13_logging_pytest.py
Run tests : pytest backend/13_logging_pytest.py
"""

import logging

import pytest

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        logger.error("Attempted division by zero")
        raise ValueError("Cannot divide by zero")
    return a / b


@pytest.mark.parametrize("a, b, expected", [(2, 3, 5), (-1, 1, 0)])
def test_add(a, b, expected):
    assert add(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


if __name__ == "__main__":
    logger.debug("Hidden because level is INFO")
    logger.info("App started")
    logger.warning("Cache miss for user_id=42")
    print("divide(10, 2) =", divide(10, 2))
