from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.service.auth import login_exist_user, register_new_user
from src.schema.auth import LoginUser, RegisterUser


auth_router = APIRouter(prefix="/api",tags=["Api"])

@auth_router.post("/register")
def register_user(user: RegisterUser, db:Session = Depends(get_db)):
    return register_new_user(user,db)

@auth_router.post("/login")
def login_user(user: LoginUser, db: Session = Depends(get_db)):
    return login_exist_user(user, db)