from fastapi import Header, HTTPException, status
from .database import fake_users_db
from .schemas import User

def get_current_user(x_user_id: int = Header(..., alias="X-User-ID")):
    user = fake_users_db.get(x_user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return User(**user)