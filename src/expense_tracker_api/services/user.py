from expense_tracker_api.schemas.user import UserCreate, UserResponse
from expense_tracker_api.models import User
from expense_tracker_api.database.session import get_db

from sqlalchemy import select
from sqlalchemy.orm import Session

db = get_db()

def create_user(db: Session, data: UserCreate) -> User | None:
  existing = db.scalar(select(User).where(User.username == data.username))
  if existing():
    return None

  user = UserCreate(data.username, data.email, data.password)
  db.add(user)
  db.commit()
  db.refresh()

  return user
