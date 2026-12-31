# Python Practice

Structured Python examples and mini-projects for core Python and backend interview prep.

```text
Python/
├── basics/          # 01–05: Core Python (stdlib only)
├── intermediate/    # 06–10: Modules, Files, Decorators, Async, Typing/Pydantic
├── backend/         # 11–14: HTTP APIs, SQLite, Logging/Pytest, FastAPI
├── Fastapi/         # Standalone FastAPI app with Pydantic schemas & theory notes
├── projects/        # Mini-projects (github-fetcher, product_model, user_data_manager)
├── python_project/  # Standalone project template (main.py, utils/, requirements.txt)
├── requirements.txt # Shared dependencies for topics 10, 11, 13, 14
└── .gitignore
```

> **Repo boundaries:** Core Python & backend here. DSA is in a separate DSA repo. LLMs/RAG/LangChain/agents are in a separate GenAI repo.

---

## Contents

### `basics/` *(stdlib only)*
- [x] `01_fundamentals.py` — Variables, types, `==` vs `is`, mutable vs immutable
- [x] `02_collections.py` — Lists, tuples, sets, dicts, shallow vs deep copy
- [x] `03_functions.py` — Functions, defaults, `*args`, `**kwargs`, lambda
- [x] `04_oop.py` — Classes, inheritance, dataclasses
- [x] `05_exceptions.py` — `try`/`except`, custom errors

### `intermediate/`
- [x] `06_modules_and_envs.py` — Modules, venv, `__name__ == "__main__"`
- [x] `07_files_json_csv.py` — Text files, JSON, CSV
- [x] `08_decorators_generators.py` — Decorators, generators, iterators
- [x] `09_asyncio.py` — `async`/`await` and `asyncio.gather`
- [x] `10_type_hints_pydantic.py` — Type hints & Pydantic

### `backend/`
- [x] `11_http_apis.py` — REST API calls with `httpx`
- [x] `12_sql_sqlite.py` — SQL & `sqlite3` (stdlib only)
- [x] `13_logging_pytest.py` — Logging & Pytest
- [x] `14_fastapi.py` — FastAPI basics

### `Fastapi/`
Standalone FastAPI practice app with Pydantic request validation and documentation:
- `app/main.py` — FastAPI routes (`POST /users`, `POST /status`)
- `app/schemas.py` — Pydantic `UserCreate` schema
- `readme.md` — FastAPI theory, core concepts, and run instructions
- `requirements.txt` — Pinned dependencies

### `projects/`
- `github-fetcher/`
- `product_model/`
- `user_data_manager/`
- `README.md` — Project ideas & goals

### `python_project/`
- `main.py` & `utils/` — Standalone Python project setup
- `requirements.txt`

---

## Setup

Core topics (`01`–`09`, `12`) require no third-party packages. For topics `10`, `11`, `13`, and `14`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Run Examples

```powershell
# Run any standalone script
python basics/01_fundamentals.py
python intermediate/09_asyncio.py
python backend/12_sql_sqlite.py

# Run FastAPI lesson (from repo root)
uvicorn backend.14_fastapi:app --reload

# Run standalone FastAPI app
cd Fastapi
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Interactive API docs are available at `http://127.0.0.1:8000/docs` while uvicorn is running.

---

## Optional Topics
NumPy, Pandas, multiprocessing, GIL/internals.
