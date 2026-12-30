# 02 — Lists, Tuples, Sets & Dictionaries

**Why it matters:** Choosing the right built-in collection directly impacts readability, correctness, and performance in backend APIs and data preprocessing pipelines.

## Core Concepts
| Collection | Ordered | Mutable | Duplicates | Lookup |
|------------|---------|---------|------------|--------|
| `list`     | Yes     | Yes     | Yes        | O(n)   |
| `tuple`    | Yes     | No      | Yes        | O(n)   |
| `set`      | No      | Yes     | No         | O(1)   |
| `dict`     | Yes (3.7+) | Yes  | Keys: No   | O(1)   |

- **Comprehensions:** Concise syntax for building lists, sets, and dicts.
- **Unpacking:** `first, *rest = [1, 2, 3, 4]`.
- **Copying:** `copy.copy()` (shallow) vs `copy.deepcopy()` (recursive copy of nested objects).

## Common Mistakes
- Modifying a list while iterating over it (iterate over a copy or build a new list).
- Using a mutable object (like a `list` or `dict`) as a dict key or set element (`TypeError: unhashable type`).
- Creating an empty set with `{}` (that creates an empty `dict`; use `set()`).
- Using `d[key]` when the key might be missing instead of `d.get(key, default)`.

## Interview Questions
1. **When should you use a `tuple` instead of a `list`?**
   For fixed, heterogeneous records, hashable dict keys, or signaling data shouldn't be mutated.
2. **Why is membership testing (`x in s`) faster on a `set` than a `list`?**
   Sets use hash tables (average O(1)), while lists scan linearly (O(n)).
3. **What is the difference between a shallow copy and a deep copy?**
   A shallow copy creates a new outer container but keeps references to inner objects; a deep copy recursively duplicates inner objects.
4. **How does `dict.get()` differ from `dict.setdefault()`?**
   `get()` returns a default without modifying the dict; `setdefault()` inserts the default if the key is missing.

## How to Run
```bash
python 02_collections/examples.py
python 02_collections/exercises.py
```
