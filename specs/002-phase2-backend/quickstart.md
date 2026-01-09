# Quickstart Guide: Phase II Backend Implementation

## Prerequisites

- Python 3.11+
- FastAPI
- SQLModel
- python-jose[cryptography]
- Neon Serverless PostgreSQL database
- Better Auth for JWT generation

## Environment Variables

Set these environment variables:

```bash
DATABASE_URL="postgresql://username:password@neon-host.region.neon.tech/dbname"
BETTER_AUTH_SECRET="your-better-auth-secret"
BETTER_AUTH_URL="https://your-domain.better-auth.com"
```

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── config/
│   └── settings.py         # Application settings and environment loading
├── database/
│   ├── __init__.py
│   ├── engine.py           # Database engine configuration
│   └── session.py          # Session dependency
├── models/
│   ├── __init__.py
│   └── task.py             # Task SQLModel definition
├── schemas/
│   ├── __init__.py
│   └── task.py             # Pydantic schemas for request/response
├── auth/
│   ├── __init__.py
│   └── jwt.py              # JWT verification utilities
├── dependencies/
│   ├── __init__.py
│   └── auth.py             # Authentication dependencies
├── routes/
│   ├── __init__.py
│   └── tasks.py            # Task API routes
├── utils/
│   ├── __init__.py
│   └── exceptions.py       # Custom exception handlers
└── requirements.txt        # Python dependencies
```

## Installation

1. Install dependencies:
```bash
pip install fastapi uvicorn sqlmodel python-jose[cryptography] psycopg2-binary
```

2. Create the database tables:
```bash
# This would typically be handled by your app startup or a migration tool
```

## Running the Application

```bash
uvicorn main:app --reload
```

## API Usage

### Authentication

All API requests require a JWT token in the Authorization header:

```bash
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  https://your-backend/api/user123/tasks
```

### Example Requests

#### Get all tasks for a user:
```bash
GET /api/{user_id}/tasks
Authorization: Bearer YOUR_JWT_TOKEN
```

#### Create a new task:
```bash
POST /api/{user_id}/tasks
Authorization: Bearer YOUR_JWT_TOKEN
Content-Type: application/json

{
  "title": "New task",
  "description": "Task description",
  "completed": false
}
```

#### Update a task:
```bash
PUT /api/{user_id}/tasks/{task_id}
Authorization: Bearer YOUR_JWT_TOKEN
Content-Type: application/json

{
  "title": "Updated task",
  "description": "Updated description",
  "completed": true
}
```

#### Toggle task completion:
```bash
PATCH /api/{user_id}/tasks/{task_id}/complete
Authorization: Bearer YOUR_JWT_TOKEN
Content-Type: application/json

{
  "completed": true
}
```

#### Delete a task:
```bash
DELETE /api/{user_id}/tasks/{task_id}
Authorization: Bearer YOUR_JWT_TOKEN
```

## Key Features

1. **JWT Authentication**: Every request must include a valid JWT token
2. **User Isolation**: Users can only access their own tasks
3. **CRUD Operations**: Full create, read, update, delete functionality
4. **Task Completion Toggle**: Special endpoint to toggle completion status
5. **Data Validation**: Input validation according to specification
6. **Error Handling**: Proper HTTP status codes and error messages