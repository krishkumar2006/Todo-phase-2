# Implementation Plan: Phase II Backend Implementation

**Feature Branch**: `002-phase2-backend`
**Spec File**: `spec.md`
**Created**: 2026-01-09
**Status**: Draft

## Technical Context

- **Backend Framework**: FastAPI
- **Database**: Neon Serverless PostgreSQL
- **ORM**: SQLModel
- **Authentication**: JWT tokens from Better Auth
- **Environment Variables**:
  - DATABASE_URL: Neon PostgreSQL connection string
  - BETTER_AUTH_SECRET: JWT signing secret
  - BETTER_AUTH_URL: Better Auth instance URL
- **Security Requirements**:
  - JWT verification on all endpoints
  - User ID validation in token vs URL
  - Data isolation between users
- **API Structure**: RESTful endpoints under /api/{user_id}/tasks

## Constitution Check

- [ ] All implementation will follow Agentic Dev Stack workflow
- [ ] Only authorized technology stack will be used: Python 3.11+, FastAPI, SQLModel, Neon Serverless PostgreSQL, python-jose (JWT verification), Pydantic
- [ ] All backend APIs will require valid JWT authentication
- [ ] All database queries will be filtered by authenticated user_id
- [ ] Manual coding by human developer is strictly prohibited
- [ ] All actions will be traceable to written specifications in /specs directory
- [ ] The backend will be fully compatible with Next.js App Router frontend and Better Auth JWT flow

## Gates

- [ ] Security: All endpoints require JWT authentication
- [ ] Isolation: Users can only access their own tasks
- [ ] Compatibility: API responses match frontend expectations
- [ ] Performance: Response times under 500ms for normal operations
- [ ] Error Handling: Proper HTTP status codes and error messages

## Phase 0: Outline & Research

### Unknowns Identified

1. **NEEDS CLARIFICATION**: JWT token structure from Better Auth
2. **NEEDS CLARIFICATION**: Specific database schema for tasks table
3. **NEEDS CLARIFICATION**: Error response format expected by frontend
4. **NEEDS CLARIFICATION**: Rate limiting requirements

### Research Tasks

1. Investigate Better Auth JWT token structure
2. Research Neon PostgreSQL best practices for serverless
3. Examine frontend API consumption patterns
4. Determine optimal error response format

## Phase 1: Design & Contracts

### Data Model

Based on the feature specification, the Task entity will have:
- id (UUID, primary key)
- user_id (string, indexed)
- title (string, 1-200 chars)
- description (string, optional, max 1000 chars)
- completed (boolean, default false)
- created_at (datetime, auto-generated)
- updated_at (datetime, auto-generated)

### API Contracts

1. GET /api/{user_id}/tasks - Retrieve user's tasks
2. POST /api/{user_id}/tasks - Create a new task
3. GET /api/{user_id}/tasks/{id} - Get specific task
4. PUT /api/{user_id}/tasks/{id} - Update entire task
5. PATCH /api/{user_id}/tasks/{id}/complete - Toggle completion status
6. DELETE /api/{user_id}/tasks/{id} - Delete a task

## Phase 2: Implementation Plan

### Stage 1: Project Initialization
- [ ] Create backend project structure under `/backend`
- [ ] Initialize FastAPI application entry point
- [ ] Configure application settings and environment loading
- [ ] Verify environment variables

### Stage 2: Database Configuration
- [ ] Configure SQLModel engine using Neon PostgreSQL
- [ ] Implement database session dependency
- [ ] Define database initialization logic
- [ ] Ensure safe connection handling for serverless DB

### Stage 3: Database Models
- [ ] Implement `Task` SQLModel model
- [ ] Apply schema from requirements
- [ ] Add indexes on user_id and completed
- [ ] Configure automatic timestamps

### Stage 4: Authentication Layer
- [ ] Create JWT verification utility module
- [ ] Implement token extraction from Authorization header
- [ ] Verify JWT signature using BETTER_AUTH_SECRET
- [ ] Validate token expiry
- [ ] Extract authenticated user_id
- [ ] Create reusable dependency: `get_current_user()`

### Stage 5: Route Structure
- [ ] Create `/routes/tasks.py`
- [ ] Register routes under `/api/`
- [ ] Apply authentication dependency globally or per route
- [ ] Enforce URL user_id vs token user_id matching

### Stage 6: Task CRUD Endpoints
- [ ] Implement GET /api/{user_id}/tasks
- [ ] Implement POST /api/{user_id}/tasks
- [ ] Implement GET /api/{user_id}/tasks/{id}
- [ ] Implement PUT /api/{user_id}/tasks/{id}
- [ ] Implement DELETE /api/{user_id}/tasks/{id}
- [ ] Implement PATCH /api/{user_id}/tasks/{id}/complete

### Stage 7: Validation & Business Rules
- [ ] Validate task title and description lengths
- [ ] Handle invalid input gracefully
- [ ] Ensure idempotent completion toggle
- [ ] Return correct HTTP status codes

### Stage 8: Error Handling
- [ ] Standardize error responses
- [ ] Implement exception handling
- [ ] Avoid leaking internal details
- [ ] Handle 400, 401, 403, 404 errors appropriately

### Stage 9: Frontend Integration Support
- [ ] Ensure CORS compatibility with frontend
- [ ] Verify Authorization header handling
- [ ] Confirm JSON response shapes are frontend-safe
- [ ] Ensure all endpoints match API spec exactly

### Stage 10: Final Verification
- [ ] Verify all endpoints require JWT
- [ ] Verify user isolation for all operations
- [ ] Confirm Neon DB persistence
- [ ] Confirm no spec violations

## Deliverables

- [ ] Fully functional FastAPI backend
- [ ] Secure JWT-protected REST APIs
- [ ] Neon PostgreSQL integration
- [ ] Frontend-compatible API responses