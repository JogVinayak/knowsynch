from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""

    PROJECT_NAME: str = "KnowSynch API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # CORS
    BACKEND_CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:3000",
    ]

    # MongoDB
    MONGODB_URL: str = "mongodb://admin:password123@localhost:27017/"
    MONGODB_DB_NAME: str = "knowsynch"

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()
