from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from .. import database as db
from ..schemas import Post, PostCreate, User, Like, Comment, CommentCreate
from ..dependencies import get_current_user

router = APIRouter()

@router.post("/", response_model=Post, status_code=status.HTTP_201_CREATED)
def create_post(
    post: PostCreate, 
    current_user: User = Depends(get_current_user)
):
    # Create new post
    new_post = {
        "id": db.post_id_counter,
        "text": post.text,
        "owner_id": current_user.id
    }
    
    db.fake_posts_db.append(new_post)
    db.post_id_counter += 1
    
    return Post(**new_post)

@router.get("/", response_model=List[Post])
def get_all_posts():
    return [Post(**post) for post in db.fake_posts_db]

@router.delete("/{post_id}")
def delete_post(
    post_id: int, 
    current_user: User = Depends(get_current_user)
):
    # Find the post
    post_to_delete = None
    for post in db.fake_posts_db:
        if post["id"] == post_id:
            post_to_delete = post
            break
    
    if not post_to_delete:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # Check ownership
    if post_to_delete["owner_id"] != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this post"
        )
    
    # Remove post
    db.fake_posts_db.remove(post_to_delete)
    
    # Remove associated likes and comments
    db.fake_likes_db[:] = [like for like in db.fake_likes_db if like["post_id"] != post_id]
    db.fake_comments_db[:] = [comment for comment in db.fake_comments_db if comment["post_id"] != post_id]
    
    return {"message": f"Post {post_id} deleted successfully"}

@router.post("/{post_id}/like", response_model=Like)
def like_post(
    post_id: int,
    current_user: User = Depends(get_current_user)
):
    # Check if post exists
    post_exists = any(post["id"] == post_id for post in db.fake_posts_db)
    if not post_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # Check if already liked
    existing_like = next(
        (like for like in db.fake_likes_db 
         if like["post_id"] == post_id and like["user_id"] == current_user.id), 
        None
    )
    
    if existing_like:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Post already liked by this user"
        )
    
    # Create new like
    new_like = {
        "id": db.like_id_counter,
        "post_id": post_id,
        "user_id": current_user.id
    }
    
    db.fake_likes_db.append(new_like)
    db.like_id_counter += 1
    
    return Like(**new_like)

@router.post("/{post_id}/comment", response_model=Comment)
def comment_post(
    post_id: int,
    comment: CommentCreate,
    current_user: User = Depends(get_current_user)
):
    # Check if post exists
    post_exists = any(post["id"] == post_id for post in db.fake_posts_db)
    if not post_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
    
    # Create new comment
    new_comment = {
        "id": db.comment_id_counter,
        "post_id": post_id,
        "text": comment.text,
        "user_id": current_user.id
    }
    
    db.fake_comments_db.append(new_comment)
    db.comment_id_counter += 1
    
    return Comment(**new_comment)

@router.get("/{post_id}/likes", response_model=List[Like])
def get_post_likes(post_id: int):
    post_likes = [like for like in db.fake_likes_db if like["post_id"] == post_id]
    return [Like(**like) for like in post_likes]

@router.get("/{post_id}/comments", response_model=List[Comment])
def get_post_comments(post_id: int):
    post_comments = [comment for comment in db.fake_comments_db if comment["post_id"] == post_id]
    return [Comment(**comment) for comment in post_comments]