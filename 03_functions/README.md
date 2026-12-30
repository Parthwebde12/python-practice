# 03 — Functions, Lambda, `*args` & `**kwargs`

**Why it matters:** Clean function signatures, closures, and flexible argument passing are the foundation of decorators, middleware, and API handlers.

## Core Concepts
- **Parameters:** positional, keyword, default values, positional-only (`/`), keyword-only (`*`).
- **`*args` & `**kwargs`:** Collect extra positional args as a `tuple` and keyword args as a `dict`.
- **First-class functions:** Functions can be stored in variables, passed as arguments, and returned from other functions.
- **Lambda:** Single-expression anonymous function (`lambda x: x * 2`), best used with `sorted(key=...)`.
- **Scope (LEGB):** Local → Enclosing → Global → Built-in.
- **Closures:** Inner function that remembers variables from its enclosing scope.

## Common Mistakes
- **Mutable default argument bug:** `def add(item, items=[])` shares the same list across calls. Always use `items=None`.
- Overusing `lambda` for complex logic instead of a named `def`.
- Forgetting `nonlocal` when reassigning an enclosing scope variable inside a closure.

## Interview Questions
1. **Why are mutable default arguments dangerous in Python?**
   Default values are evaluated once at function definition time, not on each call, so mutations persist across calls.
2. **What is the difference between `*args` and `**kwargs`?**
   `*args` captures extra positional arguments as a tuple; `**kwargs` captures extra keyword arguments as a dict.
3. **What is the LEGB rule?**
   Python resolves variable names in order: Local, Enclosing, Global, Built-in.
4. **What is a closure?**
   A nested function that captures and retains access to variables from its enclosing scope even after the outer function has returned.

## How to Run
```bash
python 03_functions/examples.py
python 03_functions/exercises.py
```
