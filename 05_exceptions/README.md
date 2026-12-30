# 05 — Exception Handling

**Why it matters:** Reliable backend services fail explicitly, clean up resources safely, and surface actionable error messages instead of silently swallowing bugs.

## Core Concepts
- **`try / except / else / finally`:**
  - `except`: runs when a matching exception is raised.
  - `else`: runs only if **no** exception occurred in `try`.
  - `finally`: always runs (cleanup).
- **Specific exceptions:** Always catch the narrowest exception type (`ValueError`, `KeyError`, etc.).
- **Custom exceptions:** Inherit from `Exception` to represent domain errors clearly.
- **Exception chaining:** `raise ServiceError("...") from err` preserves the original traceback.
- **Context managers (`with`):** Guarantee resource cleanup via `__enter__` / `__exit__` (or `@contextmanager`).

## Common Mistakes
- Using bare `except:` or swallowing errors with `except Exception: pass` (hides bugs and catches `KeyboardInterrupt`).
- Wrapping a huge block of code inside `try` instead of just the line that can fail.
- Forgetting `from err` when re-raising a wrapped exception.

## Interview Questions
1. **When does the `else` block run in `try/except/else/finally`?**
   Only when the `try` block completes without raising an exception.
2. **Why avoid bare `except:`?**
   It catches system-exiting exceptions like `KeyboardInterrupt` and `SystemExit`, making debugging and shutdown harder.
3. **What is exception chaining (`raise ... from err`)?**
   It raises a new domain-specific exception while preserving the original cause in `__cause__`.
4. **How does a context manager (`with`) work?**
   It calls `__enter__()` on entry and guarantees `__exit__()` runs on exit, even if an exception is raised.

## How to Run
```bash
python 05_exceptions/examples.py
python 05_exceptions/exercises.py
```
