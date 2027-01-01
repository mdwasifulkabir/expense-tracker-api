from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from expense_tracker_api.database.session import get_db
from expense_tracker_api.schemas.user import UserCreate, UserResponse
from expense_tracker_api.models import User
from expense_tracker_api.services.user import create_user, get_user_by_id

router = APIRouter(
  prefix = "/user"
)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def add_user(data: UserCreate, db: Session = Depends(get_db)):
  user = create_user(db, data)

  if user is None:
    raise HTTPException(
      status_code = status.HTTP_409_CONFLICT,
      detail="A user with this username or email already exists"
    )

  return user

@router.get("/", response_model=UserResponse)
def get_user_by_id(id, db:Session = Depends(get_db)):
  user = get_user_by_id(id, db)

  if user is None:
    raise HTTPException(
      status_code=status.HTTP_404_NOT_FOUND,
      detail="User not found"
    )

  return user