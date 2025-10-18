from pydantic import BaseModel
from typing import List, Optional

class User(BaseModel):
    id: int
    username: str

class PostCreate(BaseModel):
    text: str

class Post(BaseModel):
    id: int
    text: str
    owner_id: int

class Like(BaseModel):
    id: int
    post_id: int
    user_id: int

class CommentCreate(BaseModel):
    text: str

class Comment(BaseModel):
    id: int
    post_id: int
    text: str
    user_id: int