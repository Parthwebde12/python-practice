"""13 - Logging & Pytest (run tests: pytest backend/13_logging_pytest.py)."""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logging.info("App started")
logging.warning("Low disk space")


def add(a, b):
    return a + b


def test_add():
    assert add(2, 3) == 5
