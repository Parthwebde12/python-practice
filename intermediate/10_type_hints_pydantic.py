"""10 - Type Hints & Pydantic (install: pip install pydantic)."""


# Type hints are for humans, editors & linters
def add(a: int, b: int) -> int:
    return a + b


print("add(2, 3):", add(2, 3))

# Pydantic validates data at runtime
try:
    from pydantic import BaseModel, Field

    class User(BaseModel):
        name: str
        age: int = Field(gt=0)

    print("Pydantic user:", User(name="Asha", age="25"))
except ImportError:
    print("Tip: pip install pydantic to run the Pydantic part.")
