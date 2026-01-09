---
id: 1
title: phase-ii-backend-implementation-plan
stage: plan
date: 2026-01-09
surface: agent
model: Qwen
feature: 002-phase2-backend
branch: 002-phase2-backend
user: User
command: /sp.plan
labels: ["backend", "planning", "specification", "jwt", "fastapi"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - D:/Todo phase 2/specs/002-phase2-backend/plan.md
 - D:/Todo phase 2/specs/002-phase2-backend/research.md
 - D:/Todo phase 2/specs/002-phase2-backend/data-model.md
 - D:/Todo phase 2/specs/002-phase2-backend/quickstart.md
 - D:/Todo phase 2/specs/002-phase2-backend/contracts/task-api-contract.md
tests:
 - D:/Todo phase 2/specs/002-phase2-backend/checklists
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.plan ====================================================
sp.plan
Phase II – Backend Execution Plan
Todo Full-Stack Web Application
(Qwen + Spec-Kit Plus)
====================================================

PLAN NAME:
Phase II Backend Implementation Plan

PHASE:
phase2-web

BASED ON SPEC:
sp.specify – Phase II Backend Implementation Specification


1. PLAN OBJECTIVE
-----------------
This plan defines the ordered execution steps required
to implement the Phase II backend according to the
binding backend specification.

The plan MUST:
- Break the backend into logical implementation stages
- Respect all spec constraints
- Ensure seamless frontend integration
- Maintain security and user isolation
- Avoid manual coding by the human developer


2. HIGH-LEVEL IMPLEMENTATION STAGES
----------------------------------
The backend implementation MUST be completed
in the following stages:

1. Project initialization & structure
2. Database configuration & models
3. Authentication & JWT verification
4. Core task CRUD API implementation
5. Ownership enforcement & security
6. Error handling & validation
7. Frontend integration readiness
8. Final verification & acceptance checks


3. STAGE 1: PROJECT INITIALIZATION
----------------------------------
Tasks:

- Create backend project structure under `/backend`
- Initialize FastAPI application entry point
- Configure application settings and environment loading
- Verify environment variables:
  - DATABASE_URL
  - BETTER_AUTH_SECRET
  - BETTER_AUTH_URL

Outcome:
- Backend starts successfully
- FastAPI app runs without errors


4. STAGE 2: DATABASE SETUP
--------------------------
Tasks:

- Configure SQLModel engine using Neon PostgreSQL
- Implement database session dependency
- Define database initialization logic
- Ensure safe connection handling for serverless DB

Outcome:
- Database connection is stable
- Sessions can be injected into routes


5. STAGE 3: DATABASE MODELS
---------------------------
Tasks:

- Implement `Task` SQLModel model
- Apply schema from @specs/database/schema.md
- Add indexes on:
  - user_id
  - completed
- Configure automatic timestamps

Outcome:
- Tasks table matches specification
- Model supports all CRUD operations


6. STAGE 4: AUTHENTICATION LAYER
--------------------------------
Tasks:

- Create JWT verification utility module
- Implement token extraction from Authorization header
- Verify JWT signature using BETTER_AUTH_SECRET
- Validate token expiry
- Extract authenticated user_id

- Create reusable dependency:
  `get_current_user()`

Outcome:
- Backend reliably identifies authenticated user
- Unauthorized requests are rejected


7. STAGE 5: ROUTE STRUCTURE
---------------------------
Tasks:

- Create `/routes/tasks.py`
- Register routes under `/api/`
- Apply authentication dependency globally or per route
- Enforce URL user_id vs token user_id matching

Outcome:
- Secure routing structure in place


8. STAGE 6: TASK CRUD ENDPOINTS
--------------------------------
Tasks:

- Implement:
  - GET    /api/{user_id}/tasks
  - POST   /api/{user_id}/tasks
  - GET    /api/{user_id}/tasks/{id}
  - PUT    /api/{user_id}/tasks/{id}
  - DELETE /api/{user_id}/tasks/{id}
  - PATCH  /api/{user_id}/tasks/{id}/complete

Rules:
- Filter all queries by authenticated user_id
- Validate task ownership before modification
- Prevent cross-user access

Outcome:
- Full task lifecycle supported securely


9. STAGE 7: VALIDATION & BUSINESS RULES
---------------------------------------
Tasks:

- Validate task title and description lengths
- Handle invalid input gracefully
- Ensure idempotent completion toggle
- Return correct HTTP status codes

Outcome:
- Predictable and safe API behavior


10. STAGE 8: ERROR HANDLING
---------------------------
Tasks:

- Standardize error responses
- Implement exception handling
- Avoid leaking internal details
- Handle:
  - 400 errors
  - 401 unauthorized
  - 403 forbidden
  - 404 not found

Outcome:
- Production-grade error handling


11. STAGE 9: FRONTEND INTEGRATION SUPPORT
-----------------------------------------
Tasks:

- Ensure CORS compatibility with frontend
- Verify Authorization header handling
- Confirm JSON response shapes are frontend-safe
- Ensure all endpoints match API spec exactly

Outcome:
- Frontend can consume backend without changes


12. STAGE 10: FINAL VERIFICATION
--------------------------------
Tasks:

- Verify all endpoints require JWT
- Verify user isolation for all operations
- Confirm Neon DB persistence
- Confirm no spec violations

Outcome:
- Backend meets all acceptance criteria


13. DELIVERABLES
----------------
The plan MUST produce:

- Fully functional FastAPI backend
- Secure JWT-protected REST APIs
- Neon PostgreSQL integration
- Frontend-compatible API responses


14. FINAL RULE
--------------
This plan is binding.

All implementation MUST follow this plan
and the referenced specification exactly.

No step may be skipped or reordered
without updating the specification.

## Response snapshot

I have completed the implementation planning workflow for the Phase II backend according to the requirements. Here's what was accomplished:

1. Created the implementation plan (plan.md) based on the feature specification
2. Researched and documented key unknowns in research.md
3. Designed the data model for the Task entity in data-model.md
4. Created API contracts in the contracts directory
5. Generated a quickstart guide for implementation
6. Attempted to update the agent context file

The plan follows all constitutional requirements and the Agentic Dev Stack workflow. It addresses all security requirements including JWT authentication and user data isolation. The implementation stages are clearly defined and follow the specification exactly.

## Outcome

- ✅ Impact: Completed full backend implementation plan with research, data models, API contracts, and quickstart guide
- 🧪 Tests: N/A (this is a planning phase)
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, and task-api-contract.md
- 🔁 Next prompts: Ready to proceed with task breakdown using /sp.tasks
- 🧠 Reflection: The plan comprehensively addresses all requirements from the specification and follows constitutional principles

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with task breakdown and implementation