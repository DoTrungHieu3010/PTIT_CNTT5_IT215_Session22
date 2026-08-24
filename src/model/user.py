from sqlalchemy import Column, Enum, Integer, String

from src.database.database import Base

class User(Base):
    __tablename__ = "user"
    
    id = Column(Integer,primary_key=True, autoincrement=True)
    username = Column(String(100),unique=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    role = Column(Enum("user", "admin"), name="role", default="user", nullable=False)
    password = Column(String(100), nullable=False)
    