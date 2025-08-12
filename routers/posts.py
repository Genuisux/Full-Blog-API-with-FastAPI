# routers/posts.py
from fastapi import APIRouter, Query, Body
from typing import List, Optional
from models import BlogPost

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

# In-memory "database" for demonstration (can be moved to a separate db.py later)
posts_db = [
    BlogPost(id=1, title="My First Blog Post", content="This is the content of my first post.", author="Alice", category="Tech"),
    BlogPost(id=2, title="Cooking Basics", content="Learn to cook simple meals.", author="Bob", category="Food", published=False),
    BlogPost(id=3, title="FastAPI for Beginners", content="A quick guide to getting started with FastAPI.", author="Alice", category="Tech"),
    BlogPost(id=4, title="Travel Diary: Paris", content="My adventures in the city of lights.", author="Charlie", category="Travel"),
]
next_post_id = len(posts_db) + 1

@router.get("/", response_model=List[BlogPost], summary="Get all blog posts with filters")
async def get_all_posts(
    author: Optional[str] = Query(None, description="Filter posts by author name"),
    category: Optional[str] = Query(None, description="Filter posts by category"),
    published: Optional[bool] = Query(None, description="Filter posts by published status"),
    limit: int = Query(10, ge=1, le=100, description="Limit the number of posts returned"),
    skip: int = Query(0, ge=0, description="Skip the first N posts")
):
    """
    Retrieves a list of all blog posts, with options to filter by author, category,
    published status, and to control pagination using `limit` and `skip`.
    """
    filtered_posts = posts_db
    if author:
        filtered_posts = [post for post in filtered_posts if post.author.lower() == author.lower()]
    if category:
        filtered_posts = [post for post in filtered_posts if post.category.lower() == category.lower()]
    if published is not None:
        filtered_posts = [post for post in filtered_posts if post.published == published]

    return filtered_posts[skip : skip + limit]

@router.get("/{post_id}", response_model=BlogPost, summary="Get a blog post by ID")
async def get_post_by_id(post_id: int):
    """
    Retrieves a single blog post using its unique integer ID.
    If the post is not found, a 'Post not found' message is returned.
    """
    for post in posts_db:
        if post.id == post_id:
            return post
    return {"message": "Post not found"}

@router.post("/", response_model=BlogPost, summary="Create a new blog post")
async def create_post(post: BlogPost = Body(..., description="The blog post data to create")):
    """
    Creates a new blog post.
    The `id` field in the request body is optional; if provided, it will be ignored and
    a new ID will be assigned automatically.
    """
    global next_post_id
    post.id = next_post_id
    posts_db.append(post)
    next_post_id += 1
    return post

