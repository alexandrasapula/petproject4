from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud, dependencies, database
from typing import List

router = APIRouter(prefix="/recipes", tags=["recipes"])


@router.post("/", response_model=schemas.Recipe)
def create_recipe(recipe: schemas.RecipeCreate, db: Session = Depends(database.get_db), user = Depends(dependencies.get_current_user)):
    return crud.create_recipe(db, recipe, user.id)


@router.get("/", response_model=List[schemas.Recipe])
def get_recipes(db: Session = Depends(database.get_db)):
    return crud.get_recipes(db)


@router.get("/search", response_model=List[schemas.Recipe])
def search_recipes(ingredients: str, db: Session = Depends(database.get_db)):
    ing_list = [i.strip() for i in ingredients.split(",")]
    return crud.search_recipes_by_ingredients(db, ing_list)
