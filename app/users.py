from sqlalchemy import Integer, Column, String
from app.db import Base, engine

class Table(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String, unique=True, index=True)

Base.metadata.create_all(bind=engine)