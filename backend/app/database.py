from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import DATABASE_URL

# SQLite needs this extra option because FastAPI uses multiple threads
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)  # the connection
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)  # makes sessions


class Base(DeclarativeBase):
    """All table classes inherit from this."""
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db      # give the session to the route
    finally:
        db.close()    # always close it afterwards