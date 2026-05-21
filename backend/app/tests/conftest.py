import os
import sys
import uuid
from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

BACKEND_DIR = Path(__file__).resolve().parents[2]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ["USE_SQLITE"] = "True"
os.environ["DATABASE_URL"] = ""
os.environ["SQLITE_PATH"] = "test_bootstrap.db"
os.environ["GOOGLE_CLIENT_ID"] = "test-client-id.apps.googleusercontent.com"

from app.core.database import Base, get_db
from app.models import User
from app.utils.auth import create_access_token, hash_password
from main import app


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    db_path = BACKEND_DIR / "app" / "tests" / f"test_backend_{uuid.uuid4().hex}.db"
    engine = create_engine(
        f"sqlite:///{db_path}",
        connect_args={"check_same_thread": False},
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
        expire_on_commit=False,
    )

    Base.metadata.create_all(bind=engine)

    db = TestingSessionLocal()
    db.add(
        User(
            id=1,
            username="tester",
            email="tester@example.com",
            hashed_password=hash_password("testpass123"),
            is_verified=True,
        )
    )
    db.commit()
    db.close()

    def override_get_db():
        session = TestingSessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    if db_path.exists():
        db_path.unlink()


@pytest.fixture()
def auth_headers() -> dict[str, str]:
    token = create_access_token({"sub": "1"})
    return {"Authorization": f"Bearer {token}"}
