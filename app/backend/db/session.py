from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.backend.core.config import CONNECTION_STRING
from app.backend.models.base import Base


engine = create_engine(CONNECTION_STRING)
SessionLocal = sessionmaker(bind=engine, autocommit=False, expire_on_commit=False)
