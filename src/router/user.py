from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.database.database import get_db
from src.service.user import get_all_user

router = APIRouter(prefix="/user",tags=["User"])

@router.get("")
def get_users(db: Session = Depends(get_db)):
    return get_all_user(db)