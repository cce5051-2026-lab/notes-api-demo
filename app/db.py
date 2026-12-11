"""Database helpers. The notes live in one SQLite file."""

import os
import sqlite3
from collections.abc import Generator
from contextlib import contextmanager


def db_path() -> str:
    return os.environ.get("NOTES_DB", "notes.db")


@contextmanager
def connect() -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    try:
        with conn:  # commits on success, rolls back on error
            yield conn
    finally:
        conn.close()


def init_db() -> None:
    with connect() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS notes ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "title TEXT NOT NULL, "
            "body TEXT NOT NULL)"
        )


def add_note(title: str, body: str) -> int:
    with connect() as conn:
        cur = conn.execute(
            "INSERT INTO notes (title, body) VALUES (?, ?)", (title, body)
        )
        if cur.lastrowid is None:  # never after an INSERT, but the type allows it
            raise RuntimeError("the database did not return an id")
        return cur.lastrowid


def get_note(note_id: int) -> sqlite3.Row | None:
    with connect() as conn:
        return conn.execute(
            "SELECT id, title, body FROM notes WHERE id = ?", (note_id,)
        ).fetchone()
