from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app import db
from app.notes import check_title


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()  # create the table when the server starts
    yield


app = FastAPI(title="Notes API", lifespan=lifespan)


class NoteIn(BaseModel):
    title: str
    body: str = ""


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    try:
        title = check_title(note.title)
    except ValueError as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    note_id = db.add_note(title, note.body)
    return {"id": note_id, "title": title, "body": note.body}


@app.get("/notes/{note_id}")
def read_note(note_id: int):
    row = db.get_note(note_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"id": row["id"], "title": row["title"], "body": row["body"]}
