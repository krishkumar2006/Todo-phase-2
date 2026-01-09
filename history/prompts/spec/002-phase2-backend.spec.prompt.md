---
id: 2
title: "phase2-backend-spec"
stage: spec
date: "2026-01-09"
surface: "agent"
model: "Qwen"
feature: "phase2-backend"
branch: "002-phase2-backend"
command: "/sp.specify"
labels: ["spec", "backend", "authentication", "fastapi"]
links:
  spec: "../specs/002-phase2-backend/spec.md"
  ticket: null
  adr: null
  pr: null
files:
  - "../specs/002-phase2-backend/spec.md"
  - "../specs/002-phase2-backend/checklists/requirements.md"
tests: []
outcome: "Successfully created backend specification for Phase II Todo application with JWT authentication and Neon PostgreSQL integration."
evaluation: "Specification meets all requirements with clear user scenarios, functional requirements, and success criteria."
---

# Prompt History Record

## PROMPT_TEXT

```
==================================================== sp.specify Phase II – BACKEND ONLY SPECIFICATION Todo Full-Stack Web Application (Qwen + Spec-Kit Plus) ==================================================== SPEC NAME: Phase II Backend Implementation Specification PHASE: phase2-web SCOPE: Backend only (FastAPI + Database + Auth Verification) 1. PURPOSE ---------- This specification defines the complete backend implementation for Phase II of the Todo application. The goal is to build a secure, production-grade REST API that supports a multi-user Todo application and integrates seamlessly with the existing Next.js frontend. All backend functionality must be implemented using Qwen in a strict spec-driven workflow. Manual coding by the human developer is NOT allowed. 2. IN-SCOPE RESPONSIBILITIES ---------------------------- The backend MUST: - Implement RESTful APIs for task management - Use FastAPI as the backend framework - Use SQLModel ORM for all database operations - Connect to Neon Serverless PostgreSQL - Enforce user isolation using JWT authentication - Verify JWT tokens issued by Better Auth - Filter all task data by authenticated user - Provide proper error handling and HTTP status codes - Be fully compatible with the frontend implementation 3. OUT-OF-SCOPE RESPONSIBILITIES -------------------------------- The backend MUST NOT: - Implement signup or login logic - Store or manage user passwords - Render any UI or HTML pages - Use frontend authentication libraries - Decode or issue JWTs on behalf of Better Auth - Modify frontend code or specs 4. TECHNOLOGY CONSTRAINTS ------------------------- Allowed technologies: - Python 3.11+ - FastAPI - SQLModel - Neon Serverless PostgreSQL - python-jose (JWT verification) - Pydantic Disallowed: - Any frontend framework - Any alternative backend framework - Any database other than PostgreSQL - Any authentication system other than JWT verification 5. ENVIRONMENT VARIABLES (MANDATORY) ------------------------------------ The backend MUST use the following environment variables: DATABASE_URL=<from .env> BETTER_AUTH_SECRET=<shared JWT secret> BETTER_AUTH_URL=<frontend base URL> Example: DATABASE_URL=postgresql://neondb_owner:*****@ep-odd-bar-***.neon.tech/neondb?sslmode=require BETTER_AUTH_SECRET=zGYCTwYZ4FJlj352jcmkUvF230fVckz8 BETTER_AUTH_URL=http://localhost:3000 6. SPEC AUTHORITIES (MANDATORY) -------------------------------- The agent MUST read and comply with: - @specs/overview.md - @specs/features/task-crud.md - @specs/features/authentication.md - @specs/api/rest-endpoints.md - @specs/database/schema.md - /backend/CLAUDE.md (as backend rules only) 7. BACKEND ARCHITECTURE RULES ------------------------------ - All routes MUST be under `/api/` - Use modular structure: - main.py → FastAPI app entry - db.py → Database engine & session - models.py → SQLModel models - auth.py → JWT verification utilities - routes/ → Task-related endpoints - Use dependency injection for: - Database sessions - Authenticated user extraction 8. AUTHENTICATION & SECURITY ----------------------------- - The backend MUST require a valid JWT token on ALL API endpoints. - JWT token MUST be extracted from: Authorization: Bearer <token> - The backend MUST: - Verify JWT signature using BETTER_AUTH_SECRET - Validate token expiry - Extract user_id from token payload - The backend MUST reject: - Missing token → 401 Unauthorized - Invalid token → 401 Unauthorized - User mismatch → 403 Forbidden - The backend MUST NOT: - Trust user_id from request params without token validation 9. API ENDPOINTS (REQUIRED) ---------------------------- The backend MUST implement the following endpoints exactly as defined: GET /api/{user_id}/tasks POST /api/{user_id}/tasks GET /api/{user_id}/tasks/{id} PUT /api/{user_id}/tasks/{id} DELETE /api/{user_id}/tasks/{id} PATCH /api/{user_id}/tasks/{id}/complete Rules: - `{user_id}` MUST match authenticated user from JWT - All task queries MUST be filtered by user_id - No cross-user data access is allowed 10. DATABASE RULES ------------------ The backend MUST: - Use SQLModel for all queries - Implement the `tasks` table as defined in: @specs/database/schema.md Task fields: - id (PK) - user_id (string, indexed) - title (required) - description (optional) - completed (boolean) - created_at - updated_at - Automatically set timestamps - Enforce data integrity 11. BUSINESS LOGIC RULES ------------------------ - Task title validation (1–200 chars) - Description max length (1000 chars) - Completion toggle MUST be idempotent - Update and delete MUST verify task ownership - Return 404 if task does not exist 12. ERROR HANDLING ------------------ The backend MUST: - Return JSON error responses - Use appropriate HTTP status codes: - 400 → Validation errors - 401 → Unauthorized - 403 → Forbidden - 404 → Not found - 500 → Internal server error - Never leak internal errors or secrets 13. FRONTEND INTEGRATION GUARANTEE ---------------------------------- The backend MUST be fully compatible with: - Next.js App Router frontend - Better Auth JWT flow - Centralized API client (`/lib/api.ts`) Responses MUST be predictable and frontend-safe. 14. ACCEPTANCE CRITERIA ----------------------- The backend is considered complete when: - All endpoints work with JWT authentication - Each user only sees their own tasks - Neon database stores tasks persistently - Frontend can fully manage tasks without errors - No backend logic violates this specification 15. FINAL RULE -------------- This specification is binding. Any backend behavior not defined here or in referenced specs is INVALID. All implementation decisions must be justified by this document.
```

## RESPONSE_TEXT

Successfully created the Phase II Backend Implementation specification with comprehensive user scenarios, functional requirements, and success criteria. The specification includes all required elements:

1. User stories prioritized by importance (P1-P3)
2. Detailed acceptance scenarios for each user story
3. Edge cases identification
4. 14 functional requirements covering all aspects of the backend implementation
5. Key entities (Task and User)
6. 5 measurable success criteria
7. Alignment with project constitution

The specification ensures:
- JWT authentication on all endpoints
- User data isolation
- Proper error handling
- Compatibility with the frontend
- Compliance with technology constraints (FastAPI, SQLModel, Neon PostgreSQL)

A quality checklist was also created to validate the specification meets all requirements.