from expense_tracker_api.schemas.user import UserCreate, UserResponse
from expense_tracker_api.models import User

from sqlalchemy import select
from sqlalchemy.orm import Session

def create_user(db: Session, data: UserCreate) -> User | None:
  existing = db.scalar(select(User).where(User.username == data.username))
  if existing:
    return None

  user = UserCreate(
    username = data.username, 
    email = data.email, 
    password = data.password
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
