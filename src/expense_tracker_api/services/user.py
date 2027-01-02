from expense_tracker_api.schemas.user import UserCreate, UserResponse
from expense_tracker_api.models import User
from expense_tracker_api.core.security import hash_password

from sqlalchemy import select, or_
from sqlalchemy.orm import Session

def create_user(db: Session, data: UserCreate) -> User | None:
  existing = db.scalar(
    select(User).where(
      or_(
        User.username == data.username,
        User.email == data.email
      )
    )
  )
  if existing:
    return None

  user = User(
    username = data.username, 
    email = data.email, 
    hashed_password = hash_password(data.password)
  )

  db.add(user)
  db.commit()
  db.refresh(user)

  return user

def get_user_by_id(db: Session, id: int) -> User | None:
  user = db.scalar(select(User).where(User.id == id))

  if user is None:
    return None

  return user
