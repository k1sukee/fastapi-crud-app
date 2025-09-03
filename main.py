from fastapi import FastAPI, Depends
from pydantic import EmailStr, BaseModel
import uvicorn
from typing import Annotated
from config import router as user_router
from sqlalchemy.orm import Session
from app.session import get_db
from app.users import Table as User

app = FastAPI(tags=["Users"])
app.include_router(user_router, tags=['create_user'])

#Models

@app.get("/users/")
def read_all_users(db : Session = Depends(get_db)):
    return db.query(User).all()

@app.get("/users/{user_id}")
def get_user(user_id : int, db : Session = Depends(get_db)):
    return db.query(User).filter(User.id == user_id).first()

@app.delete("/users/{user_id}")
def delete_user(user_id : int, db : Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
        return {"message": "User deleted successfully"}
    return {"message": "User not found"}


if __name__ == '__main__':
    uvicorn.run(app="main:app", host="127.0.0.1", port=8000, reload=True)