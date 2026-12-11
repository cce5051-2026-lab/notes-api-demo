# notes-api-demo

A small notes API (FastAPI + SQLite) used in CCE 5001 lesson 05 to demo code-quality checks: linting, static analysis, unit tests, integration tests and an end-to-end test.

## Run it

You need [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try the API. The notes are kept in `notes.db`.

| Method | Path | What it does |
|---|---|---|
| GET | `/health` | Says the server is up |
| POST | `/notes` | Creates a note, returns `201` and the note |
| GET | `/notes/{id}` | Returns one note, or `404` if there is none |

## The checks

```
uv run ruff check            # lint and static analysis
uv run ruff format --check   # formatting
uv run pytest                # unit and integration tests
```

The end-to-end test is a Postman collection in `postman/`. Start the server, import the collection into Postman, and run it with the Collection Runner. It uses the variable `baseUrl`, which is `http://127.0.0.1:8000` by default.

| Where | Kind of check | Needs a running server? |
|---|---|---|
| `pyproject.toml` (`[tool.ruff]`) | Lint, format, static analysis | No, reads the code only |
| `tests/unit/` | Unit tests: one function, no web, no database | No |
| `tests/integration/` | Integration tests: the API and a real (temporary) database together | No, `TestClient` runs the app inside pytest |
| `postman/` | End-to-end test: the real server, over HTTP | Yes |

## Stages

Each stage is a Git tag. Each one adds a check, and that check finds mistakes that were already in the code. Six mistakes in all.

| Tag | Check added | Mistakes it found |
|---|---|---|
| `01-app` | none | (the app, with all six mistakes) |
| `02-lint` | ruff | 1. an unused import, 2. messy formatting, 3. SQL built with an f-string (rule `S608`, SQL injection) |
| `03-unit` | pytest unit tests | 4. a title of exactly 100 characters was rejected (`>=` instead of `>`) |
| `04-integration` | pytest integration tests | 5. a missing note crashed the server (500) instead of returning 404 |
| `05-e2e` | Postman collection | 6. the real server used an in-memory database by default, so every request that touched a note failed with "no such table". The tests never saw it, because they always set their own database. |

One more mistake was fixed at `02-lint` that none of these checks can find: `add_note` promised to return an `int`, but `cur.lastrowid` can be `None`. A type checker (mypy, Pyright or ty) finds that; ruff does not check types.

To look at the code at a stage:

```
git switch --detach 03-unit
git switch main               # back to the latest
```
