# Python Practice

Simple, beginner-friendly Python examples for interview prep — flattened into just 3 folders.

```text
Python/
├── basics/         # 01–05: Core Python
├── intermediate/   # 06–10: Modules, Files, Decorators, Async, Typing/Pydantic
├── backend/        # 11–14: HTTP APIs, SQL, Logging/Pytest, FastAPI
└── projects/       # Recommended practice projects
```

> **Repo boundaries:** Core Python & backend here. DSA is in my DSA repo. LLMs/RAG/LangChain/agents are in my GenAI repo.

---

## Roadmap

### `basics/` (stdlib only)
- [ ] `01_fundamentals.py` — Variables, types, `==` vs `is`, mutable vs immutable
- [ ] `02_collections.py` — Lists, tuples, sets, dicts, shallow vs deep copy
- [ ] `03_functions.py` — Functions, defaults, `*args`, `**kwargs`, lambda
- [ ] `04_oop.py` — Classes, inheritance, dataclasses
- [ ] `05_exceptions.py` — `try`/`except`, custom errors

### `intermediate/`
- [ ] `06_modules_and_envs.py` — Modules, venv, `__name__ == "__main__"`
- [ ] `07_files_json_csv.py` — Text files, JSON, CSV
- [ ] `08_decorators_generators.py` — Decorators, generators, iterators
- [ ] `09_asyncio.py` — `async`/`await` and `asyncio.gather`
- [ ] `10_type_hints_pydantic.py` — Type hints & Pydantic (`pip install pydantic`)

### `backend/`
- [ ] `11_http_apis.py` — REST API calls with `httpx`
- [ ] `12_sql_sqlite.py` — SQL & `sqlite3` (stdlib only)
- [ ] `13_logging_pytest.py` — Logging & Pytest
- [ ] `14_fastapi.py` — FastAPI basics (`uvicorn backend.14_fastapi:app --reload`)

---

## Run Any File
```bash
python basics/01_fundamentals.py
python intermediate/09_asyncio.py
python backend/12_sql_sqlite.py
```

Optional topics (not in core path): NumPy, Pandas, multiprocessing, GIL/internals.
