from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field, EmailStr
from typing import Annotated
from app.session import get_db
from sqlalchemy.orm import Session
from app.users import Table



router = APIRouter()

class UserIn(BaseModel):
    id : int 
    username : Annotated[str, Field(min_length=3, max_length=200)]
    email : EmailStr
    password : Annotated[str, Field(min_length=6, max_length=100)]

class UserOut(BaseModel):
    id : int
    email : EmailStr
    username : str


@router.post("/users",response_model=UserOut)
async def create_user(user : UserIn, db : Session = Depends(get_db)):
    user_info = Table(
        id=user.id,
        username=user.username,
        email=user.email,
        password=user.password
    )
    db.add(user_info)
    db.commit()
    db.refresh(user_info)
    return user_info

