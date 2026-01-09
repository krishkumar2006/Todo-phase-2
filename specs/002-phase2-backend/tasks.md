# Tasks: Phase II Backend Implementation

**Input**: Design documents from `/specs/[002-phase2-backend]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- **Backend**: `backend/src/`
- Paths shown below assume backend project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are ACTUAL tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure under `/backend` per implementation plan
- [x] T002 Initialize Python project with FastAPI, SQLModel, python-jose dependencies in backend/
- [x] T003 [P] Configure linting and formatting tools (ruff, black) in backend/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Setup database schema and migrations framework in backend/database/
- [x] T005 [P] Implement authentication/authorization framework in backend/auth/jwt.py
- [x] T006 [P] Setup API routing and middleware structure in backend/routes/
- [x] T007 Create base models/entities that all stories depend on in backend/models/task.py
- [x] T008 Configure error handling and logging infrastructure in backend/utils/exceptions.py
- [x] T009 Setup environment configuration management in backend/config/settings.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Manage Personal Tasks Securely (Priority: P1) 🎯 MVP

**Goal**: Enable a logged-in user to create, view, update, and delete their personal tasks through the Todo application with proper authentication and data isolation.

**Independent Test**: The system can be tested by having a user log in, create tasks, view only their tasks, update them, and delete them. The user should never see tasks belonging to other users.

### Implementation for User Story 1

- [x] T010 [P] [US1] Create Task SQLModel in backend/models/task.py
- [x] T011 [P] [US1] Create Task request/response schemas in backend/schemas/task.py
- [x] T012 [US1] Implement TaskService in backend/services/task_service.py (depends on T010)
- [x] T013 [US1] Implement GET /api/{user_id}/tasks endpoint in backend/routes/tasks.py
- [x] T014 [US1] Implement POST /api/{user_id}/tasks endpoint in backend/routes/tasks.py
- [x] T015 [US1] Implement GET /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [x] T016 [US1] Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [x] T017 [US1] Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py
- [x] T018 [US1] Add validation and error handling for User Story 1
- [x] T019 [US1] Add logging for task operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Authenticate API Requests (Priority: P2)

**Goal**: Ensure all API requests to the backend are authenticated using JWT tokens issued by Better Auth to prevent unauthorized access to user data.

**Independent Test**: API requests without valid JWT tokens should be rejected with 401 Unauthorized status, while requests with valid tokens should be processed normally.

### Implementation for User Story 2

- [x] T020 [P] [US2] Enhance JWT verification utility in backend/auth/jwt.py
- [x] T021 [US2] Create reusable get_current_user dependency in backend/dependencies/auth.py
- [x] T022 [US2] Apply authentication dependency to all task endpoints in backend/routes/tasks.py
- [x] T023 [US2] Implement user_id validation in token vs URL in backend/dependencies/auth.py
- [x] T024 [US2] Add 401 Unauthorized error handling for invalid/missing tokens
- [x] T025 [US2] Add 403 Forbidden error handling for user_id mismatch

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Complete Tasks Efficiently (Priority: P3)

**Goal**: Allow users to mark their tasks as complete/incomplete with a simple API call, without having to update the entire task object.

**Independent Test**: A user can send a PATCH request to toggle the completion status of a task, and the system should update only the completion field.

### Implementation for User Story 3

- [x] T026 [P] [US3] Add PATCH request schema for completion toggle in backend/schemas/task.py
- [x] T027 [US3] Implement toggle_completion method in TaskService in backend/services/task_service.py
- [x] T028 [US3] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/routes/tasks.py
- [x] T029 [US3] Add validation for completion toggle endpoint
- [x] T030 [US3] Add logging for completion toggle operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T031 [P] Documentation updates in backend/docs/
- [x] T032 Code cleanup and refactoring across all modules
- [x] T033 Performance optimization across all stories
- [x] T034 [P] Additional unit tests in backend/tests/unit/
- [x] T035 Security hardening of all endpoints
- [x] T036 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Integrates with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Integrates with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Create Task SQLModel in backend/models/task.py"
Task: "Create Task request/response schemas in backend/schemas/task.py"

# Launch all endpoints for User Story 1 together:
Task: "Implement GET /api/{user_id}/tasks endpoint in backend/routes/tasks.py"
Task: "Implement POST /api/{user_id}/tasks endpoint in backend/routes/tasks.py"
Task: "Implement GET /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py"
Task: "Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py"
Task: "Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/routes/tasks.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Constitution Alignment

All tasks must align with the project constitution:

- Implementation must be performed by defined agents and skills only
- Only authorized technology stack may be used: Python 3.11+, FastAPI, SQLModel ORM, Neon Serverless PostgreSQL, python-jose (JWT verification), Pydantic
- All backend APIs must require valid JWT authentication
- All database queries must be filtered by authenticated user_id
- Manual coding by human developer is strictly prohibited
- All actions must be traceable to written specifications in /specs directory

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence