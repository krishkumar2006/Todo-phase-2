<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles: None (completely new constitution)
Added sections: All sections from the Hackathon 2 – Phase II Todo application constitution
Removed sections: Original template placeholders
Templates requiring updates:
- ✅ .specify/templates/plan-template.md - Updated to align with new principles
- ✅ .specify/templates/spec-template.md - Updated to align with new principles
- ✅ .specify/templates/tasks-template.md - Updated to align with new principles
- ⚠️  .specify/commands/*.md - Need to verify no outdated references
- ⚠️  README.md - May need updates to reflect new principles
Follow-up TODOs:
- TODO(RATIFICATION_DATE): Date of original adoption
-->

# Hackathon 2 – Phase II Todo Full-Stack Web Application Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### I. PROJECT PURPOSE
<!-- The objective is to transform a Phase I console-based Todo app into a modern, multi-user, full-stack web application using an agentic, spec-driven workflow. -->
This constitution governs the development of Phase II of the Hackathon Todo application. The objective is to transform a Phase I console-based Todo app into a modern, multi-user, full-stack web application using an agentic, spec-driven workflow. All development must be performed using Qwen as the sole LLM and Spec-Kit Plus as the specification authority. Manual coding by the human developer is strictly prohibited.

### II. DEVELOPMENT PARADIGM
<!-- Write Specs → Generate Plan → Break into Tasks → Implement via Agents and Skills -->
The project MUST follow the Agentic Dev Stack workflow: Write Specs → Generate Plan → Break into Tasks → Implement via Agents and Skills. All actions taken by the system must be traceable to written specifications located in the /specs directory.

### III. AUTHORIZED TECHNOLOGY STACK
<!-- Frontend: Next.js 16+, TypeScript, Tailwind CSS; Backend: Python FastAPI, SQLModel ORM; Database: Neon Serverless PostgreSQL; Authentication: Better Auth, JWT-based authentication -->
Only the following technologies are allowed:
- Frontend: Next.js 16+, TypeScript, Tailwind CSS
- Backend: Python FastAPI, SQLModel ORM
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (Frontend), JWT-based authentication (Backend verification)
- Spec System: GitHub Spec-Kit Plus
- LLM: Qwen (exclusive)

### IV. SPEC-KIT AUTHORITY
<!-- Specifications are the single source of truth -->
Specifications are the single source of truth. The agent system MUST read relevant spec files before implementation, follow acceptance criteria exactly, reject ambiguous or missing requirements, and not infer features not defined in specs. Spec locations: /specs/overview.md, /specs/features/*, /specs/api/*, /specs/database/*, /specs/ui/*.

### V. AGENT GOVERNANCE
<!-- All implementation must be performed by defined agents and skills -->
All implementation must be performed by defined agents and skills. Agents must operate only within their declared scope, skills must be reusable, modular, and deterministic, no agent may bypass authentication or authorization rules, no agent may modify specs unless explicitly instructed, and primary agent orchestration is mandatory.

### VI. API CONSTITUTION
<!-- All backend APIs must adhere to JWT authentication requirements -->
All backend APIs must adhere to the following: All routes are under /api/, all routes require a valid JWT, authorization header must be "Authorization: Bearer <token>", user_id extracted from JWT must match the user_id in the API path, requests without valid JWT return 401 Unauthorized, and cross-user data access is strictly forbidden.

### VII. AUTHENTICATION & SECURITY PRINCIPLES
<!-- Authentication is stateless and token-based -->
Authentication is stateless and token-based. Rules: Better Auth issues JWT on frontend, FastAPI verifies JWT using shared secret, shared secret must be identical in frontend and backend, JWT expiry must be enforced, backend must never trust client-provided user_id alone. Security goals: User isolation, stateless backend auth, no shared session storage.

### VIII. DATA OWNERSHIP & ISOLATION
<!-- Each task MUST belong to exactly one authenticated user -->
Each task MUST belong to exactly one authenticated user. Enforcement rules: All database queries must be filtered by authenticated user_id, task ownership must be checked on every CRUD operation, users can only view, update, or delete their own tasks. Violation of data isolation is a critical failure.

### IX. FRONTEND CONSTITUTION
<!-- Frontend requirements for App Router, components, and API communication -->
Frontend must use App Router conventions, use server components by default, use client components only for interactivity, communicate with backend via a single API client, attach JWT token to every backend request. UI must be responsive and spec-compliant.

### X. BACKEND CONSTITUTION
<!-- Backend requirements for FastAPI, SQLModel, and error handling -->
Backend must use FastAPI with clear route separation, use SQLModel for all database interactions, never expose unauthenticated endpoints, handle errors using HTTPException, return consistent JSON responses.

### XI. PHASE BOUNDARIES
<!-- This constitution applies ONLY to Phase II: Full-Stack Web Application -->
This constitution applies ONLY to Phase II: Full-Stack Web Application. It must implement: Task CRUD operations, User authentication, JWT-secured APIs, Persistent storage. Chatbot and AI features belong to Phase III and are explicitly excluded.

### XII. EVALUATION & COMPLIANCE
<!-- Compliance evaluation criteria -->
Compliance is evaluated based on: Adherence to specs, correct use of agents and skills, proper authentication enforcement, clear separation of concerns, no manual code intervention. Process correctness is as important as final output.

### XIII. FINAL DECLARATION
<!-- Declaration about demonstrating agentic, spec-driven software development -->
This project is intentionally designed to demonstrate agentic, spec-driven software development. Any deviation from this constitution invalidates the Phase II implementation.

## Additional Constraints
Technology stack requirements as specified in Principle III, compliance with all authentication and security requirements, adherence to the authorized development paradigm using agents and skills only.

## Development Workflow
All development must follow the Write Specs → Generate Plan → Break into Tasks → Implement via Agents and Skills workflow. Code review requirements must verify compliance with all constitutional principles. All implementations must be traceable to written specifications.

## Governance
This constitution supersedes all other practices. Amendments require documentation, approval, and migration plan. All PRs/reviews must verify compliance. Complexity must be justified. Use appropriate guidance files for runtime development guidance.

**Version**: 1.1.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-09
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->