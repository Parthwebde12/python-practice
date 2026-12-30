# 04 — Object-Oriented Programming (OOP)

**Why it matters:** Service classes, repository patterns, custom schemas, and SDK wrappers rely on clean OOP, dataclasses, and abstract interfaces.

## Core Concepts
- **Classes & instances:** `__init__` initializes instance state; `self` refers to the instance.
- **Class vs instance attributes:** Class attributes are shared across instances; instance attributes belong to `self`.
- **Methods:** instance (`self`), `@classmethod` (`cls` — alternative constructors), `@staticmethod` (utility grouped on class).
- **Encapsulation:** `_protected` (convention) and `__private` (name-mangling); `@property` for controlled access.
- **Dunder methods:** `__repr__`, `__str__`, `__eq__`, `__len__`.
- **Inheritance vs composition:** Prefer composition ("has-a") over deep inheritance ("is-a").
- **ABCs (`abc.ABC`):** Define required interfaces with `@abstractmethod`.
- **Dataclasses (`@dataclass`):** Auto-generate `__init__`, `__repr__`, and `__eq__` for data containers.

## Common Mistakes
- Defining mutable class attributes (e.g., `tags = []` on the class body) so all instances share the same list.
- Forgetting `super().__init__(...)` when overriding `__init__` in a subclass.
- Overusing inheritance when composition is simpler and easier to test.

## Interview Questions
1. **Difference between `__str__` and `__repr__`?**
   `__str__` is user-friendly display text; `__repr__` is unambiguous and meant for developers/debugging.
2. **Difference between `@classmethod` and `@staticmethod`?**
   `@classmethod` receives the class (`cls`) and is great for factory methods; `@staticmethod` receives neither `self` nor `cls`.
3. **Why use `@dataclass`?**
   It removes boilerplate (`__init__`, `__repr__`, `__eq__`) for classes that primarily hold data.
4. **How does Python handle private attributes?**
   By convention (`_name`) and name mangling (`__name` → `_ClassName__name`); it does not enforce strict privacy.

## How to Run
```bash
python 04_oop/examples.py
python 04_oop/exercises.py
```
