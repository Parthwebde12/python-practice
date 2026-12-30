"""10 - Type Hints & Pydantic (install: pip install pydantic)."""

print("=== 1. Type Hints (helpful for editors/linters, NOT enforced at runtime) ===")


def greet(name: str, age: int | None = None) -> str:
    if age is None:
        return f"Hello, {name}!"
    return f"Hello, {name}! Age: {age}"


print(" ", greet("Asha"))
print(" ", greet("Riya", 24))

print("\n=== 2. Pydantic v2 (runtime validation & type conversion) ===")
try:
    from pydantic import BaseModel, Field, ValidationError

    class User(BaseModel):
        name: str
        age: int = Field(gt=0, description="Must be positive")
        active: bool = True

    u = User(name="Asha", age="25")  # "25" is auto-converted to int 25
    print("  Valid user:", u)
    print("  As dict   :", u.model_dump())

    try:
        User(name="Dev", age=-5)
    except ValidationError as err:
        print("  Caught invalid user error:", err.errors()[0]["msg"])
except ImportError:
    print("  Tip: run `pip install pydantic` to execute the Pydantic demo.")
