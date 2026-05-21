import sys
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from sqlalchemy.orm import Session

BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import settings
from app.core.database import Base, SessionLocal, engine
from app.core.logging import setup_logging
from app.core.mongo import init_mongo
from app.models import User
from app.routers.auth import router as auth_router
from app.routers.goals import router as goals_router
from app.routers.journal import router as journal_router
from app.routers.mood import router as mood_router
from app.routers.reminder import router as reminder_router
from app.routers.trigger import router as trigger_router
from app.utils.auth import get_current_user, hash_password


setup_logging(settings.LOG_LEVEL, settings.LOG_FILE)


def ensure_demo_user() -> None:
    db: Session = SessionLocal()
    try:
        existing = db.query(User).filter(User.id == 1).first()
        if existing:
            existing.hashed_password = hash_password("demo123")
            existing.is_verified = True
            db.commit()
            return
        demo_user = User(
            id=1,
            username="demo_user",
            email="demo@example.com",
            hashed_password=hash_password("demo123"),
            first_name="Demo",
            last_name="User",
            is_verified=True,
        )
        db.add(demo_user)
        db.commit()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(_: FastAPI):
    try:
        Base.metadata.create_all(bind=engine)
        ensure_demo_user()
    except Exception as exc:
        print(f"Startup warning: SQL database initialization skipped ({exc})")
    
    # Initialize MongoDB if URI is configured
    mongo_client = None
    try:
        mongo_client = await init_mongo()
        print("MongoDB connected successfully")
    except Exception as exc:
        print(f"Startup warning: MongoDB initialization skipped ({exc})")
    
    yield
    
    # Cleanup: close MongoDB client on shutdown
    if mongo_client:
        mongo_client.close()


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.API_TITLE,
        description=settings.API_DESCRIPTION,
        version=settings.API_VERSION,
        debug=settings.DEBUG,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        allow_methods=settings.CORS_ALLOW_METHODS,
        allow_headers=settings.CORS_ALLOW_HEADERS,
    )
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=settings.ALLOWED_HOSTS,
    )

    app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
    app.include_router(
        mood_router,
        prefix="/api/moods",
        tags=["Moods"],
        dependencies=[Depends(get_current_user)],
    )
    app.include_router(
        trigger_router,
        prefix="/api/triggers",
        tags=["Triggers"],
        dependencies=[Depends(get_current_user)],
    )
    app.include_router(
        reminder_router,
        prefix="/api/reminders",
        tags=["Reminders"],
        dependencies=[Depends(get_current_user)],
    )
    app.include_router(
        journal_router,
        prefix="/api/journal",
        tags=["Journal"],
        dependencies=[Depends(get_current_user)],
    )
    app.include_router(
        goals_router,
        prefix="/api/goals",
        tags=["Goals"],
        dependencies=[Depends(get_current_user)],
    )

    @app.get("/", tags=["Health"])
    async def root():
        return {
            "message": f"Welcome to {settings.APP_NAME}",
            "version": settings.API_VERSION,
            "environment": settings.ENVIRONMENT,
            "docs_url": "/docs",
        }

    @app.get("/health", tags=["Health"])
    async def health_check():
        return {
            "status": "healthy",
            "app": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "database": settings.resolved_database_url.split("://", maxsplit=1)[0],
        }

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level=settings.LOG_LEVEL.lower(),
    )
