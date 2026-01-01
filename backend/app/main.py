from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import connect_to_mongo, close_mongo_connection
from app.api.routes import study_sessions, flashcards, tests, progress


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan events"""
    # Startup: Connect to MongoDB
    await connect_to_mongo()
    yield
    # Shutdown: Close MongoDB connection
    await close_mongo_connection()


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

# Set up CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to KnowSynch API",
        "version": settings.VERSION,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


# Include routers
app.include_router(
    study_sessions.router,
    prefix=f"{settings.API_V1_STR}/study-sessions",
    tags=["study-sessions"]
)

app.include_router(
    flashcards.router,
    prefix=f"{settings.API_V1_STR}/flashcards",
    tags=["flashcards"]
)

app.include_router(
    tests.router,
    prefix=f"{settings.API_V1_STR}/tests",
    tags=["tests"]
)

app.include_router(
    progress.router,
    prefix=f"{settings.API_V1_STR}/progress",
    tags=["progress"]
)
