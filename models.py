# models.py
from pydantic import BaseModel
from typing import Optional

class BlogPost(BaseModel):
    id: Optional[int] = None  # Will be assigned by the API for new posts
    title: str
    content: str
    author: str
    category: str
    published: bool = True

