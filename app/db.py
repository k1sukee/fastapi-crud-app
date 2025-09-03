from sqlalchemy import create_engine
from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column, sessionmaker

engine = create_engine("sqlite:///./app.db", echo=False)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass