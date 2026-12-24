from datetime import date, datetime
from enum import Enum

from sqlalchemy import ForeignKey, DateTime, Date, String, func, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from expense_tracker_api.database.base import Base

class User(Base):
  __tablename__ = "users"

  id: Mapped[int] = mapped_column(primary_key=True)
  email: Mapped[str] = mapped_column(
    String(255),
    unique=True,
    nullable=False)

  hashed_password: Mapped[str] = mapped_column(
    String,
    nullable = False
  )

  created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    server_default = func.now(),
    nullable = False
  ) 

class TransactionType(str, Enum):
  INCOME = "income"
  EXPENSE = "expense"

class Category(Base):
  __tablename__ = "categories"

  #To prevent duplicate category name for one user
  __table_args__ = ( 
    UniqueConstraint("name", "user_id", "uq_category_name_user")
  )

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column(unique=True)
  type: Mapped[TransactionType] = mapped_column(default=TransactionType.EXPENSE)
  user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

class Transactions(Base):
  __tablename__ = "transactions"

  id: Mapped[str] = mapped_column(primary_key=True)
  amount: Mapped[int]
  desc: Mapped[str]
  type: Mapped[TransactionType] = mapped_column(default=TransactionType.EXPENSE)
  date: Mapped[date] = mapped_column(
    Date,
    server_default=func.current_date()
  )