---
description: "Task list for Todo CLI App implementation with menu-driven interface and UV package management"
---

# Tasks: Todo CLI App

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure with UV package management

- [x] T001 Initialize Python project using UV with pyproject.toml configuration
- [x] T002 [P] Create project structure per implementation plan in src/
- [x] T003 [P] Create main.py entry point with menu-driven console interface

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create models/todo.py with Todo data model (ID, title, completed status)
- [x] T005 Create repositories/todo_repository.py with in-memory store and CRUD operations
- [x] T006 [P] Create services/todo_service.py with business logic
- [x] T007 [P] Create cli/todo_cli.py with menu-driven command-line interface
- [x] T008 Create utils/validators.py for input validation
- [x] T009 Configure error handling infrastructure for console application

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos with a title via menu-driven command-line interface, assigning a unique ID and pending status

**Independent Test**: User can run "add Buy groceries" command and see the new todo with unique ID and pending status in the list

### Implementation for User Story 1

- [x] T010 [P] [US1] Implement Todo data model with ID, title, completed status in src/models/todo.py
- [x] T011 [P] [US1] Implement in-memory repository with add operation in src/repositories/todo_repository.py
- [x] T012 [US1] Implement create_todo method in src/services/todo_service.py (depends on T010, T011)
- [x] T013 [US1] Implement add command in src/cli/todo_cli.py (depends on T012)
- [x] T014 [US1] Add validation for todo title in src/utils/validators.py
- [x] T015 [US1] Integrate add functionality in main.py menu-driven interface

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List Todos (Priority: P1)

**Goal**: Allow users to view all their todo items with IDs, titles, and current status through menu-driven interface

**Independent Test**: User can run "list" command and see all todos with ID, title, and status displayed in readable format

### Implementation for User Story 2

- [x] T016 [P] [US2] Implement get_all_todos method in src/services/todo_service.py
- [x] T017 [US2] Implement list command in src/cli/todo_cli.py (depends on T016)
- [x] T018 [US2] Add display formatting for todos in src/cli/todo_cli.py
- [x] T019 [US2] Integrate list functionality in main.py menu-driven interface

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Status (Priority: P2)

**Goal**: Enable users to mark a todo as completed or change it back to pending using the todo ID through menu-driven interface

**Independent Test**: User can run "update 1 completed" command and see the todo status change when listing todos

### Implementation for User Story 3

- [x] T020 [P] [US3] Implement update_todo_status method in src/services/todo_service.py
- [x] T021 [US3] Implement update command in src/cli/todo_cli.py (depends on T020)
- [x] T022 [US3] Add validation for todo ID in src/utils/validators.py
- [x] T023 [US3] Integrate update functionality in main.py menu-driven interface

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Todo (Priority: P2)

**Goal**: Allow users to remove a todo from their list using the todo ID through menu-driven interface

**Independent Test**: User can run "delete 3" command and verify the todo is no longer present when listing todos

### Implementation for User Story 4

- [x] T024 [P] [US4] Implement delete_todo method in src/services/todo_service.py
- [x] T025 [US4] Implement delete command in src/cli/todo_cli.py (depends on T024)
- [x] T026 [US4] Integrate delete functionality in main.py menu-driven interface

---

## Phase 7: User Story 5 - Exit Application (Priority: P1)

**Goal**: Provide users with a clean way to exit the menu-driven todo application

**Independent Test**: User can run "exit" command and the application terminates cleanly without errors

### Implementation for User Story 5

- [x] T027 [P] [US5] Implement exit command handling in src/cli/todo_cli.py
- [x] T028 [US5] Add graceful shutdown in main.py
- [x] T029 [US5] Implement command routing for exit in main.py menu-driven interface

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T030 [P] Update README.md with menu-driven interface documentation and UV usage
- [x] T031 [P] Add error handling for invalid commands in src/cli/todo_cli.py
- [x] T032 Add input validation across all commands in src/utils/validators.py
- [x] T033 [P] Add end-to-end console tests for menu-driven workflow in tests/integration/
- [x] T034 Run comprehensive console testing to verify all features work within a single session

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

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
# Launch all components for User Story 1 together:
Task: "Implement Todo data model with ID, title, completed status in src/models/todo.py"
Task: "Implement in-memory repository with add operation in src/repositories/todo_repository.py"
Task: "Implement create_todo method in src/services/todo_service.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence