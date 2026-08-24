import bcrypt
from fastapi import HTTPException

from src.model.user import User

def hash_password(password):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        salt
    )
    return hashed_password.decode("utf-8")

def verify_password(password, hashed_password):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )

def register_new_user(user, db):
    new_user = User(
        username = user.username,
        password = hash_password(user.password)
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {
        "message" : "Thêm thông tin thành công",
        "data" : new_user
    }
    
def login_exist_user(user, db):
    users = db.query(User).filter(User.username == user.username).first()
    if users is None:
        raise HTTPException(status_code=404, detail="Tài khoàn không tồn tại")
    if verify_password(user.password, users.password):
        return {
            "message" : "Đăng nhập thành công"
        }
    return {
        "message" : "Đăng nhập thất bại"
    }