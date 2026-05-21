import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings


os.makedirs(settings.UPLOAD_DIRECTORY, exist_ok=True)
os.makedirs(os.path.dirname(settings.LOG_FILE), exist_ok=True)

engine_kwargs: dict = {"echo": settings.DEBUG, "pool_pre_ping": True}
connect_args: dict = {}

if settings.resolved_database_url.startswith("sqlite"):
    connect_args["check_same_thread"] = False
elif settings.resolved_database_url.startswith("postgresql"):
    connect_args["options"] = "-c timezone=utc"

if connect_args:
    engine_kwargs["connect_args"] = connect_args

engine = create_engine(settings.resolved_database_url, **engine_kwargs)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False,
)

Base = declarative_base()


def get_db():
    """Yield a database session for FastAPI dependencies."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
