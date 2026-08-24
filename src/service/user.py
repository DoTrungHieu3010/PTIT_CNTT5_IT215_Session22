from src.model.user import User


def get_all_user(db):
    users = db.query(User).all()
    return {
        "message" : "Lấy thông tin thành công",
        "data": users
    }
    