"""Pydantic Product model with validation and tests for valid and invalid inputs."""

from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    """Represents a product with validated fields."""

    name: str
    price: float = Field(..., gt=0, description="Must be a positive float")
    quantity: int = Field(..., gt=0, description="Must be a positive integer")
    description: Optional[str] = None


def run_tests() -> None:
    """Test valid and invalid inputs against the Product model."""
    print("=== Valid Inputs ===")
    valid_cases = [
        {
            "name": "Laptop",
            "price": 999.99,
            "quantity": 5,
            "description": "14-inch ultrabook",
        },
        {
            "name": "Notebook",
            "price": 4.5,
            "quantity": 20,
            # description omitted (optional)
        },
        {
            "name": "Pen",
            "price": 1.25,
            "quantity": 100,
            "description": None,
        },
    ]

    for case in valid_cases:
        try:
            product = Product(**case)
            print(f"PASS: {product.model_dump()}")
        except ValidationError as err:
            print(f"FAIL (unexpected): {case} -> {err}")

    print("\n=== Invalid Inputs ===")
    invalid_cases = [
        ("Negative price", {"name": "Phone", "price": -100.0, "quantity": 2}),
        ("Zero price", {"name": "Phone", "price": 0, "quantity": 2}),
        ("Negative quantity", {"name": "Phone", "price": 500.0, "quantity": -1}),
        ("Zero quantity", {"name": "Phone", "price": 500.0, "quantity": 0}),
        ("Float quantity", {"name": "Phone", "price": 500.0, "quantity": 2.5}),
        ("Missing name", {"price": 500.0, "quantity": 2}),
        ("Non-string name", {"name": 123, "price": 500.0, "quantity": 2}),
        ("Non-numeric price", {"name": "Phone", "price": "abc", "quantity": 2}),
        ("Non-numeric quantity", {"name": "Phone", "price": 500.0, "quantity": "two"}),
    ]

    for label, case in invalid_cases:
        try:
            Product(**case)
            print(f"FAIL (should have raised): {label} -> {case}")
        except ValidationError as err:
            first_error = err.errors()[0]
            print(
                f"PASS (rejected): {label} -> "
                f"{first_error['loc']}: {first_error['msg']}"
            )


if __name__ == "__main__":
    run_tests()
