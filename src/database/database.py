from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:12345@localhost:3306/session22_db"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind= engine, autoflush=False, autocommit = False)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()