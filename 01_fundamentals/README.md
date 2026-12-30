# 01 — Python Fundamentals & Data Types

**Why it matters:** Every Python and AI engineering interview expects instant fluency with types, mutability, truthiness, and equality (`==` vs `is`).

## Core Concepts
- **Built-in types:** `int`, `float`, `str`, `bool`, `NoneType`, `bytes`.
- **Dynamic & strong typing:** Variables don't have fixed types, but Python won't silently coerce incompatible types (`"5" + 5` raises `TypeError`).
- **Mutability:**
  - Immutable: `int`, `float`, `str`, `tuple`, `frozenset`, `bool`, `None`.
  - Mutable: `list`, `dict`, `set`, `bytearray`.
- **Equality vs Identity:** `==` compares values; `is` compares object identity (memory address). Always use `is None` / `is not None`.
- **Truthiness:** Falsy values are `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `()`.

## Common Mistakes
- Using `== None` instead of `is None`.
- Comparing floats directly with `==` instead of `math.isclose()`.
- Assuming `x = y` copies a mutable object (it copies the reference).
- Expecting `round(2.5)` to be `3` (Python uses banker's rounding: `round(2.5) == 2`).

## Interview Questions
1. **What is the difference between `is` and `==`?**
   `==` checks value equality (`__eq__`); `is` checks if two names point to the exact same object in memory (`id()`).
2. **Why is Python called strongly typed?**
   Because it does not implicitly convert unrelated types in operations like `"1" + 2`.
3. **What are mutable vs immutable types?**
   Mutable objects can be modified in place without changing their `id()`; immutable objects create a new object on modification.
4. **What does `bool("False")` return?**
   `True`, because any non-empty string is truthy.

## How to Run
```bash
python 01_fundamentals/examples.py
python 01_fundamentals/exercises.py
```
