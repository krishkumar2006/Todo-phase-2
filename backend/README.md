# Todo Backend

This is the backend service for the Todo application. It provides a secure, JWT-authenticated API for managing user tasks.

## Tech Stack

- Python 3.11+
- FastAPI
- SQLModel
- Neon Serverless PostgreSQL
- python-jose (JWT verification)

## Features

- JWT-based authentication and authorization
- Secure task management with user isolation
- CRUD operations for tasks
- Task completion toggling
- Input validation and error handling

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export DATABASE_URL="postgresql://username:password@neon-host.region.neon.tech/dbname"
   export BETTER_AUTH_SECRET="your-better-auth-secret"
   export BETTER_AUTH_URL="https://your-domain.better-auth.com"
   ```

3. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

All endpoints are documented in the [API Documentation](./docs/api.md).

## Project Structure

```
backend/
├── auth/                 # Authentication utilities
├── config/               # Configuration settings
├── database/             # Database setup and session management
├── dependencies/         # FastAPI dependencies
├── docs/                 # Documentation
├── models/               # SQLModel definitions
├── routes/               # API route definitions
├── schemas/              # Pydantic schemas
├── services/             # Business logic
├── utils/                # Utility functions
├── main.py              # Application entry point
└── requirements.txt     # Dependencies
```