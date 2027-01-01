from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from expense_tracker_api.database.session import get_db
from expense_tracker_api.routers import user

app = FastAPI()
app.include_router(user.router)
