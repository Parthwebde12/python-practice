# Python Practice — Interview Revision Roadmap

A focused, interview-oriented Python repository for **Python Developer** and **AI Engineering** roles.

> **Repo boundaries:**
> - **This repo (`Python`)**: Core Python and backend foundations.
> - **DSA repo**: Data structures & algorithms problem-solving.
> - **GenAI repo**: LLMs, RAG, LangChain, embeddings, AI agents.

---

## Progress Checklist

### Day 1 (Today): Core Python Foundations
- [ ] `01_fundamentals/` — Python fundamentals and data types
- [ ] `02_collections/` — Lists, tuples, sets, and dictionaries
- [ ] `03_functions/` — Functions, lambda, `*args`, and `**kwargs`
- [ ] `04_oop/` — Object-Oriented Programming
- [ ] `05_exceptions/` — Exception handling

### Upcoming
- [ ] `06_modules_and_envs/` — Modules, packages, and virtual environments
- [ ] `07_files_json_csv/` — File handling, JSON, and CSV
- [ ] `08_decorators_generators_iterators/` — Decorators, generators, and iterators
- [ ] `09_asyncio/` — Asyncio and `async`/`await`
- [ ] `10_type_hints_and_pydantic/` — Type hints and Pydantic
- [ ] `11_http_and_rest_apis/` — HTTP requests and REST API integration
- [ ] `12_sql_and_databases/` — SQL and database integration
- [ ] `13_logging_debugging_pytest/` — Logging, debugging, and Pytest
- [ ] `14_fastapi_fundamentals/` — FastAPI fundamentals

### Optional (Outside Core Path)
- [ ] NumPy & Pandas basics
- [ ] Multiprocessing vs multithreading
- [ ] Advanced Python internals (GIL, memory management, descriptors)

---

## How to Use

Each topic folder follows a consistent structure:
- `README.md` — concise summary, common mistakes, and interview Q&As.
- `examples.py` — standalone, runnable code examples.
- `exercises.py` — small practice prompts with starter code.

Run any example directly:
```bash
python 01_fundamentals/examples.py
```

---

## Setup

Topics `01`–`09` and `12` use the **Python standard library only**.  
For later topics (`10`, `11`, `13`, `14`), create a virtual environment and install dependencies:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```
