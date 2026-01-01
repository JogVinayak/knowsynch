# KnowSynch

A comprehensive Learning Management System (LMS) designed to transform students into pro learners through smart study techniques, with role-based interfaces for students, teachers, parents, administrators, office staff, and content administrators.

## Learning Techniques
1. Spaced repeatitions
2. Active recall
3. Tests
4. Feedback loop
5. Goldylocks Principle

## Getting Started

### Frontend
```bash
npm install
npm run dev
```

### Backend
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at:
- API: http://localhost:8000
- Interactive API docs: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## Tech Stack
- **Frontend**: React, TypeScript, Vite
- **Backend**: Python, FastAPI, Pydantic, Uvicorn
- **Database**: MongoDB with Beanie ODM

## Multi-Persona System

KnowSynch supports 6 distinct user personas, each with specialized interfaces and workflows:

### 1. **Student** ([Design Docs](design/student/))
- Primary learner who receives unlocked content from teachers
- Takes flashcard tests with spaced repetition
- Manages tasks in Kanban-style boards
- Tracks progress across multiple subjects
- Views mind maps and highlights notes

### 2. **Teacher** ([Design Docs](design/teacher/))
- Creates and publishes learning content (notes, flashcards, quizzes)
- Unlocks content for specific students
- Monitors student performance and progress
- Receives weekly reports on all students
- Manages multiple subjects and classes

### 3. **Parent/Guide** ([Design Docs](design/parent/))
- Monitors child's academic performance
- Receives notifications when content is unlocked
- Gets weekly KPI reports about student progress
- Helps student stay on track with tasks

### 4. **Admin** ([Design Docs](design/admin/))
- System-wide oversight and user management
- Manages teacher accounts and permissions
- Receives weekly reports on all teachers
- Monitors system health and analytics
- Academic year and semester management

### 5. **Office Staff** ([Design Docs](design/office-staff/))
- Handles teacher onboarding (create accounts, assign subjects)
- Reviews student self-registration and enrollment requests
- Assigns teachers to student-subject pairs
- Links parents to student accounts
- Manages bulk imports and data operations

### 6. **Content Admin** ([Design Docs](design/content-admin/))
- Creates and manages subject catalog
- Reviews teacher content change requests
- Approves or rejects content modifications
- Refactors and reorganizes existing content
- Defines curriculum standards and learning objectives
- Monitors content quality and effectiveness

## Design System

All personas follow a consistent Apple-inspired minimalist design:
- **Color Palette**: Muted grayish-blue (#5B7C99) with semantic colors
- **Typography**: SF Pro Display, system fonts
- **Components**: Reusable stat cards, navigation, action buttons
- **Layout**: Clean, spacious, with subtle shadows and borders

See [design/common/README.md](design/common/README.md) for detailed design guidelines.
