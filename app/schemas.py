from pydantic import BaseModel
from typing import List


class IngredientBase(BaseModel):
    name: str


class Ingredient(IngredientBase):
    id: int

    class Config:
        orm_mode = True


class RecipeBase(BaseModel):
    title: str
    steps: str
    calories: int


class RecipeCreate(RecipeBase):
    ingredients: List[str]


class Recipe(RecipeBase):
    id: int
    author_id: int
    ingredients: List[Ingredient]

    class Config:
        orm_mode = True


class CommentBase(BaseModel):
    text: str


class CommentCreate(CommentBase):
    pass


class UserBase(BaseModel):
    id: int
    username: str


class Comment(BaseModel):
    id: int
    text: str
    author: UserBase
    model_config = {"from_attributes": True}


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str
