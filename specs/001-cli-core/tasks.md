---
description: "Task list for Core CLI implementation"
---

# Tasks: Core CLI

**Input**: Design documents from `/specs/001-cli-core/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-commands.md

**Tests**: Tests are INCLUDED as per Constitution (Test-First/Test-Driven).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python project with `uv init` in root
- [x] T002 Install dependencies (`typer[all]`, `rich`, `pytest`, `ruff`) via `uv add`
- [x] T003 Create project directory structure (`src/`, `tests/`) per plan.md
- [ ] T004 [P] Configure `ruff` in `pyproject.toml` or `ruff.toml` (SKIPPED: Install issue)
- [x] T005 [P] Create `src/__init__.py` and `src/config.py` (constants like DB_PATH)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Define `Task` data class in `src/models.py` (matching data-model.md)
- [x] T007 Implement `JSONStorage` class in `src/storage.py` (load/save logic)
- [x] T008 Create `TodoService` class skeleton in `src/service.py` (inject storage)
- [x] T009 Setup `typer` app entry point in `src/main.py` and `src/cli.py`
- [x] T010 [P] Create `tests/conftest.py` with fixtures for temp `tasks.json`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add & List Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks and see them in a table.
**Independent Test**: `todo add "Test"` adds to JSON; `todo list` shows table.

### Tests for User Story 1 ⚠️

- [x] T011 [P] [US1] Write unit test for `service.add_task` in `tests/test_service.py`
- [x] T012 [P] [US1] Write unit test for `service.list_tasks` in `tests/test_service.py`
- [x] T013 [P] [US1] Write integration test for `todo add` command in `tests/test_cli.py`
- [x] T014 [P] [US1] Write integration test for `todo list` command in `tests/test_cli.py`

### Implementation for User Story 1

- [x] T015 [US1] Implement `add_task` logic in `src/service.py` (ID generation)
- [x] T016 [US1] Implement `list_tasks` logic in `src/service.py` (filtering placeholders)
- [x] T017 [US1] Implement `add` command in `src/cli.py` (arguments parsing)
- [x] T018 [US1] Implement `list` command in `src/cli.py` using `rich.console.Table`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Complete & Delete (Priority: P1)

**Goal**: Users can toggle task status and remove tasks.
**Independent Test**: `todo complete 1` updates status; `todo delete 1` removes it.

### Tests for User Story 2 ⚠️

- [x] T019 [P] [US2] Write unit test for `service.complete_task` in `tests/test_service.py`
- [x] T020 [P] [US2] Write unit test for `service.delete_task` in `tests/test_service.py`
- [x] T021 [P] [US2] Write integration test for `todo complete` in `tests/test_cli.py`
- [x] T022 [P] [US2] Write integration test for `todo delete` in `tests/test_cli.py`

### Implementation for User Story 2

- [x] T023 [US2] Implement `complete_task` in `src/service.py` (toggle status)
- [x] T024 [US2] Implement `delete_task` in `src/service.py` (remove by ID)
- [x] T025 [US2] Implement `complete` command in `src/cli.py`
- [x] T026 [US2] Implement `delete` command in `src/cli.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update & View Details (Priority: P2)

**Goal**: Users can edit details and see full description.
**Independent Test**: `todo update 1 --title "New"` works; `todo view 1` shows all fields.

### Tests for User Story 3 ⚠️

- [x] T027 [P] [US3] Write unit test for `service.update_task` in `tests/test_service.py`
- [x] T028 [P] [US3] Write unit test for `service.get_task` in `tests/test_service.py`
- [x] T029 [P] [US3] Write integration test for `todo update` in `tests/test_cli.py`
- [x] T030 [P] [US3] Write integration test for `todo view` in `tests/test_cli.py`

### Implementation for User Story 3

- [x] T031 [US3] Implement `update_task` in `src/service.py` (partial updates)
- [x] T032 [US3] Implement `get_task` in `src/service.py` (by ID)
- [x] T033 [US3] Implement `update` command in `src/cli.py` (optional args)
- [x] T034 [US3] Implement `view` command in `src/cli.py` (rich Panel)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 4 - Interactive Menu (Priority: P1)

**Goal**: Provide a menu-driven experience (Loop).
**Independent Test**: Running `python -m src.main` shows a menu.

- [x] T039 [US4] Implement `interactive()` function in `src/cli.py` using `rich.prompt`
- [x] T040 [US4] Update `main` callback in `src/cli.py` to trigger interactive mode if no command given
- [x] T041 [US4] Manual verification of the menu loop

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T035 Run `ruff check .` and fix any linting issues (SKIPPED)
- [x] T036 Add docstrings to all functions in `src/`
- [x] T037 Update `README.md` with usage instructions based on `quickstart.md`
- [x] T038 Verify all tests pass with `pytest`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies
- **Foundational (Phase 2)**: Depends on Setup completion
- **User Stories (Phase 3+)**: Depend on Foundational phase
- **Polish (Phase 6)**: Depends on all stories complete

### Implementation Strategy

1. **MVP First**: Complete Phase 1, 2, and 3. This delivers a working list app.
2. **Incremental**: Add Phase 4 (Complete/Delete) then Phase 5 (Update/View).

### Parallel Opportunities

- Tests (T011-T014, etc.) can be written while Implementation (T015-T018) starts, provided interface is agreed.
- Different User Stories (Phase 3, 4, 5) can theoretically run in parallel after Phase 2, but sequential is safer for a single developer.