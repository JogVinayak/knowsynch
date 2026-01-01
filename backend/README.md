# KnowSynch Backend API

FastAPI backend for the KnowSynch learning platform with MongoDB database.

## Features

- **Study Sessions**: Track study sessions with different learning techniques
- **Flashcards**: Spaced repetition flashcard system
- **Tests**: Create and take tests with automatic grading
- **Progress Tracking**: Monitor learning progress and statistics
- **MongoDB Integration**: Persistent data storage with MongoDB

## Tech Stack

- **FastAPI** - Modern Python web framework
- **MongoDB** - NoSQL document database
- **Beanie ODM** - Object Document Mapper for MongoDB
- **Motor** - Async MongoDB driver
- **Pydantic** - Data validation

## Prerequisites

- Python 3.13+
- MongoDB running locally on port 27017

## Setup

1. **Create and activate virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Ensure MongoDB is running:**
```bash
# Check if MongoDB is running
mongosh --eval "db.adminCommand('ping')"
```

4. **(Optional) Initialize database with sample data:**
```bash
python -m scripts.init_db
```

5. **Run the server:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## MongoDB Collections

The application uses the following MongoDB collections in the `knowsynch` database:

### study_sessions
- `user_id`: User identifier
- `topic`: Study topic
- `duration_minutes`: Session duration
- `technique`: Learning technique used
- `completed`: Session completion status
- `created_at`, `updated_at`: Timestamps

### flashcards
- `user_id`: User identifier
- `question`: Flashcard question
- `answer`: Flashcard answer
- `category`: Flashcard category
- `difficulty`: easy/medium/hard
- `next_review_date`: Next scheduled review (spaced repetition)
- `review_count`: Number of times reviewed
- `created_at`, `updated_at`: Timestamps

### tests
- `user_id`: User identifier
- `title`: Test title
- `category`: Test category
- `time_limit_minutes`: Time limit
- `questions`: Array of test questions
- `questions_count`: Total number of questions
- `created_at`: Timestamp

### test_results
- `test_id`: Reference to test
- `user_id`: User identifier
- `score`: Percentage score
- `total_questions`: Total questions
- `correct_answers`: Number correct
- `time_taken_minutes`: Time taken
- `answers`: User's answers
- `completed_at`: Timestamp

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Study Sessions
- `POST /api/v1/study-sessions/` - Create a study session
- `GET /api/v1/study-sessions/` - List all study sessions
- `GET /api/v1/study-sessions/{id}` - Get a specific session
- `PUT /api/v1/study-sessions/{id}` - Update a session
- `DELETE /api/v1/study-sessions/{id}` - Delete a session

### Flashcards
- `POST /api/v1/flashcards/` - Create a flashcard
- `GET /api/v1/flashcards/` - List flashcards (supports filtering)
- `GET /api/v1/flashcards/{id}` - Get a specific flashcard
- `PUT /api/v1/flashcards/{id}` - Update a flashcard
- `POST /api/v1/flashcards/{id}/review` - Review a flashcard (spaced repetition)
- `DELETE /api/v1/flashcards/{id}` - Delete a flashcard

### Tests
- `POST /api/v1/tests/` - Create a test
- `GET /api/v1/tests/` - List all tests
- `GET /api/v1/tests/{id}` - Get a specific test
- `POST /api/v1/tests/{id}/attempt` - Submit test answers
- `GET /api/v1/tests/{id}/results` - Get test results
- `DELETE /api/v1/tests/{id}` - Delete a test

### Progress
- `GET /api/v1/progress/stats` - Get overall statistics
- `GET /api/v1/progress/daily` - Get daily progress (last 7 days)

## Learning Techniques Supported

1. **Spaced Repetition** - Flashcards with intelligent review scheduling
2. **Active Recall** - Test-based learning
3. **Tests** - Comprehensive assessments
4. **Feedback Loop** - Progress tracking and statistics
5. **Goldilocks Principle** - Difficulty-based content organization

## Environment Variables

Create a `.env` file (optional) to override defaults:

```env
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=knowsynch
```

## Database Initialization

The `scripts/init_db.py` script creates sample data:
- 3 study sessions
- 4 flashcards
- 2 tests
- 1 test result

Run it with:
```bash
python -m scripts.init_db
```

## Troubleshooting

### MongoDB Connection Issues

If you encounter MongoDB authentication errors, ensure MongoDB is running without authentication requirements for local development.

### Port Already in Use

If port 8000 is already in use, specify a different port:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```
