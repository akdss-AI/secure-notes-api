from fastapi import APIRouter, HTTPException

from db import SessionLocal
from models import  Note
from auth import get_user_id_from_header

router = APIRouter()

@router.post("/notes")
def create_note(
    title: str,
    content: str,
    authorization: str 
):
    db = SessionLocal()

    user_id = get_user_id_from_header(
      authorization
      )

    note = Note(
        title=title,
        content=content,
        user_id=user_id
    )

    db.add(note)

    db.commit()

    db.close()

    return {
        "message": "Note created successfully"
    }
@router.get("/my-notes")
def get_my_notes(
    authorization: str
):
    db = SessionLocal()

    user_id = get_user_id_from_header(
      authorization
     )

    notes = db.query(Note)\
              .filter(Note.user_id == user_id)\
              .all()

    db.close()

    return notes
@router.put("/notes/{note_id}")
def update_note(
    note_id: int,
    new_title: str,
    authorization: str
):
    db = SessionLocal()

    user_id = get_user_id_from_header(
      authorization
     )

    note = db.query(Note)\
             .filter(Note.id == note_id)\
             .first()

    if note is None:

        db.close()

        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    if note.user_id != user_id:

        db.close()

        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    note.title = new_title

    db.commit()

    db.close()

    return {
        "message": "Note updated successfully"
    }
@router.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    authorization: str
):
    db = SessionLocal()

    user_id = get_user_id_from_header(
      authorization
     )

    note = db.query(Note)\
             .filter(Note.id == note_id)\
             .first()

    if note is None:

        db.close()

        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    if note.user_id != user_id:

        db.close()

        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    db.delete(note)

    db.commit()

    db.close()

    return {
        "message": "Note deleted successfully"
    }