from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings
from app.models.study_session import StudySession
from app.models.flashcard import Flashcard
from app.models.test import Test, TestResult


class Database:
    client: AsyncIOMotorClient = None
    database = None


db = Database()


async def connect_to_mongo():
    """Connect to MongoDB"""
    db.client = AsyncIOMotorClient(settings.MONGODB_URL, serverSelectionTimeoutMS=5000)
    db.database = db.client[settings.MONGODB_DB_NAME]

    try:
        # Initialize beanie with document models
        await init_beanie(
            database=db.database,
            document_models=[
                StudySession,
                Flashcard,
                Test,
                TestResult
            ],
            allow_index_dropping=True,
            multiprocessing_mode=True
        )
        print(f"✅ Connected to MongoDB at {settings.MONGODB_URL}")
        print(f"✅ Using database: {settings.MONGODB_DB_NAME}")
        print(f"✅ Beanie ODM initialized successfully")
    except Exception as e:
        print(f"⚠️  Beanie initialization error: {e}")
        print(f"❌ Could not initialize Beanie ODM")
        raise


async def close_mongo_connection():
    """Close MongoDB connection"""
    if db.client:
        db.client.close()
        print("Closed MongoDB connection")


def get_database():
    """Get database instance"""
    return db.database
