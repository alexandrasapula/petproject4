from sqlalchemy.orm import Session, joinedload
from . import models, schemas, utils


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = utils.get_password_hash(user.password)
    db_user = models.User(username=user.username, password_hash=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username==username).first()


def create_recipe(db: Session, recipe: schemas.RecipeCreate, user_id: int):
    db_recipe = models.Recipe(
        title=recipe.title,
        steps=recipe.steps,
        calories=recipe.calories,
        author_id=user_id
    )
    db_ingredients = []
    for ing_name in recipe.ingredients:
        ing = db.query(models.Ingredient).filter(models.Ingredient.name==ing_name).first()
        if not ing:
            ing = models.Ingredient(name=ing_name)
        db_ingredients.append(ing)
    db_recipe.ingredients = db_ingredients
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


def get_recipes(db: Session):
    return db.query(models.Recipe).all()


def get_recipe_by_id(db: Session, recipe_id: int):
    return db.query(models.Recipe).filter(models.Recipe.id==recipe_id).first()


def search_recipes_by_ingredients(db: Session, ingredients: list):
    query = db.query(models.Recipe)
    for ing in ingredients:
        query = query.filter(models.Recipe.ingredients.any(models.Ingredient.name==ing))
    return query.all()


def add_comment(db: Session, recipe_id: int, user_id: int, text: str):
    db_comment = models.Comment(text=text, recipe_id=recipe_id, author_id=user_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def get_comments(db: Session, recipe_id: int):
    return db.query(models.Comment).options(joinedload(models.Comment.author)).filter(models.Comment.recipe_id == recipe_id).all()
