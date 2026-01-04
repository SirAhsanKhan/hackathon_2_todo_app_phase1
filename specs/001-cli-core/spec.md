# Feature Specification: Core CLI

**Feature Branch**: `001-cli-core`
**Created**: 2026-01-04
**Status**: Draft
**Input**: User vision for basic Todo App (Add, Delete, Update, View, Mark Complete) using Python, Typer, and Rich.

## User Scenarios & Testing

### User Story 1 - Add & List Tasks (Priority: P1)

Users need to quickly capture tasks and see what is on their plate so they don't forget important items.

**Why this priority**: This is the minimum viable functionality to be useful. Without adding or seeing tasks, the app does nothing.

**Independent Test**:
1. Run `todo add "Test Task"` -> System confirms addition.
2. Run `todo list` -> System displays table containing "Test Task".

**Acceptance Scenarios**:

1. **Given** no tasks exist, **When** user runs `todo list`, **Then** an empty table or "No tasks found" message is displayed.
2. **Given** the app is ready, **When** user runs `todo add "Buy Milk" --description "2% fat"`, **Then** the task is saved with a unique ID and status "Pending".
3. **Given** tasks exist, **When** user runs `todo list`, **Then** a formatted table (ID, Title, Status) is shown.

---

### User Story 2 - Complete & Delete (Priority: P1)

Users need to clear tasks they have finished or no longer need to keep their list relevant.

**Why this priority**: Essential for managing the lifecycle of a task.

**Independent Test**:
1. Add a task (ID 1).
2. Run `todo complete 1` -> Verify status is "Done".
3. Run `todo delete 1` -> Verify task is removed from list.

**Acceptance Scenarios**:

1. **Given** a pending task 1, **When** user runs `todo complete 1`, **Then** the task status updates to "Done" (or ✅).
2. **Given** a completed task 1, **When** user runs `todo complete 1` (or `uncomplete`), **Then** it handles idempotency or toggles back to "Pending" (design choice: explicit `reopen` or toggle? Let's assume explicit `complete` is idempotent, maybe `uncomplete` command for reversal).
3. **Given** a task 1, **When** user runs `todo delete 1`, **Then** the task is permanently removed from storage.
4. **Given** a non-existent ID, **When** user attempts delete/complete, **Then** a clear error message is shown.

---

### User Story 3 - Update & View Details (Priority: P2)

Users need to correct mistakes or view full descriptions that might be truncated in the list view.

**Why this priority**: Enhances usability but not strictly blocking for MVP.

**Independent Test**:
1. Add task "Typo" (ID 1).
2. Run `todo update 1 --title "Fixed"`.
3. Run `todo list` -> Shows "Fixed".
4. Run `todo view 1` -> Shows full details including description.

**Acceptance Scenarios**:

1. **Given** task 1 "Old", **When** user runs `todo update 1 --title "New"`, **Then** title changes but description/status remain.
1. **Given** task 1, **When** user runs `todo view 1`, **Then** all fields (ID, Title, Description, Status, Created Date) are displayed in a detail view.

---

### User Story 4 - Interactive Menu (Priority: P1)

Users prefer a menu-driven interface so they don't have to remember specific command arguments.

**Why this priority**: Directly addresses user feedback for usability.

**Independent Test**:
1. Run `todo` (no args).
2. System displays a menu (1. Add, 2. List, etc.).
3. User selects "2" -> System lists tasks and returns to menu.
4. User selects "Exit" -> App closes.

**Acceptance Scenarios**:
1. **Given** the app is started without arguments, **When** the user hits Enter, **Then** an interactive menu is displayed.
2. **Given** the menu is active, **When** the user selects an action, **Then** that action is performed and the menu reappears (loop).

---

## Requirements
### Functional Requirements

- **FR-001**: System MUST be a CLI application invokable via a main entry point (e.g., `python -m todo` or `todo`).
- **FR-002**: System MUST persist data to a local JSON file (`data/tasks.json` relative to execution or user home - let's stick to local `tasks.json` for simplicity initially).
- **FR-003**: System MUST use `Typer` for command parsing and help generation.
- **FR-004**: System MUST use `Rich` for output formatting (tables for lists, colors for status).
- **FR-005**: Task IDs MUST be unique, auto-incrementing integers.
- **FR-006**: System MUST handle invalid inputs gracefully (e.g., deleting non-existent ID).

### Key Entities

- **Task**:
  - `id`: Integer (Unique, Auto-increment)
  - `title`: String (Mandatory)
  - `description`: String (Optional)
  - `status`: Enum/String (Pending/Done)
  - `created_at`: Timestamp (ISO 8601)
  - `updated_at`: Timestamp (ISO 8601)

## Success Criteria

### Measurable Outcomes

- **SC-001**: User can perform the full lifecycle (Add -> List -> Complete -> Delete) without unhandled exceptions.
- **SC-002**: `todo list` renders a aligned table for up to 50 tasks in under 200ms.
- **SC-003**: Code passes `ruff` linting with no errors.
