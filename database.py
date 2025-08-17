from sqlalchemy import create_engine 
from sqlalchemy.orm import declarative_base,sessionmaker


Base=declarative_base()

DB_URL="sqlite:///socialdb1.db"
engine=create_engine(DB_URL)


SessionFactory=sessionmaker(bind=engine,autoflush=False,autocommit=False)


def connect():
    db=SessionFactory()
    try:
        yield db 
    finally:
        db.close()