from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud, database, dependencies
from typing import List

router = APIRouter(prefix="/comments", tags=["comments"])


@router.post("/{recipe_id}", response_model=schemas.Comment)
def add_comment(recipe_id: int, comment: schemas.CommentCreate, db: Session = Depends(database.get_db), user = Depends(dependencies.get_current_user)):
    return crud.add_comment(db, recipe_id, user.id, comment.text)


@router.get("/{recipe_id}", response_model=List[schemas.Comment])
def get_comments(recipe_id: int, db: Session = Depends(database.get_db)):
    return crud.get_comments(db, recipe_id)
