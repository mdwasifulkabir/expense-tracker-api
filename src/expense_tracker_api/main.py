from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from expense_tracker_api.database.session import get_db

app = FastAPI()

@app.get("/db")
def test(db: Session = Depends(get_db)):
  db.execute(text("SELECT 1"))
  return {"status": "connected"}