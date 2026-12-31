from datetime import date, datetime
from enum import Enum
from decimal import Decimal

from sqlalchemy import (
  ForeignKey, 
  DateTime, 
  Date, 
  String, 
  func, 
  UniqueConstraint, 
  CheckConstraint, 
  Numeric)
from sqlalchemy.orm import Mapped, mapped_column

from expense_tracker_api.database.base import Base

class User(Base):
  __tablename__ = "users"

  id: Mapped[int] = mapped_column(primary_key=True)
  username: Mapped[str] = mapped_column(
    String(25),
    unique=True,
    nullable=False
  )
  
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
    UniqueConstraint("name", "user_id", name="uq_category_name_user"),
  )

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[str] = mapped_column()
  type: Mapped[TransactionType] = mapped_column(default=TransactionType.EXPENSE)

  user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

class Transaction(Base):
  __tablename__ = "transactions"

  id: Mapped[int] = mapped_column(primary_key=True)
  amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))
  description: Mapped[str]
  type: Mapped[TransactionType] = mapped_column(default=TransactionType.EXPENSE)
  date: Mapped[date] = mapped_column(
    Date,
    server_default=func.current_date()
  )

  user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
  category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)

class Budget(Base):
  __tablename__ = "budgets"

  __table_args__ = (
    CheckConstraint("month >= 1 AND month <= 12", name="check_valid_month"),
    CheckConstraint("year >= 2000 AND year <= 2100", name="check_valid_year")
  )

  id: Mapped[int] = mapped_column(primary_key=True)
  amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))
  month: Mapped[int]
  year: Mapped[int]

  user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
  category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)