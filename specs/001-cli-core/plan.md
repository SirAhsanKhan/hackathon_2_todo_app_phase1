# Implementation Plan: Core CLI

**Branch**: `001-cli-core` | **Date**: 2026-01-04 | **Spec**: [specs/001-cli-core/spec.md](spec.md)
**Input**: Feature specification from `specs/001-cli-core/spec.md`

## Summary

Implement the core CLI functionality for the Todo App using `Typer` for command parsing and `Rich` for output formatting. Data will be persisted in a local `tasks.json` file. This MVP includes Add, List, Update, Delete, View, Complete features, AND an Interactive Menu mode.

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: `typer[all]`, `rich`
**Storage**: Local JSON file (`tasks.json`)
**Testing**: `pytest`
**Target Platform**: Windows/Linux/Mac CLI
**Project Type**: Single CLI Application
**Performance Goals**: Instant startup, <200ms list render for <100 tasks
**Constraints**: Zero external database dependencies
**Scale/Scope**: Personal use (single user, local file)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Python Native**: ✅ Uses `uv`, `typer`, `rich`.
- **II. SDD**: ✅ Specs and Plan created.
- **III. CLI First**: ✅ Pure CLI app.
- **IV. Test-Driven**: ✅ `pytest` included in plan.
- **V. Simplicity**: ✅ JSON storage, no heavy framework.

## Project Structure

### Documentation (this feature)

```text
specs/001-cli-core/
├── plan.md              # This file
├── research.md          # Tech stack decisions
├── data-model.md        # Task entity & JSON schema
├── quickstart.md        # Run & Test instructions
├── contracts/           # CLI command definitions
└── tasks.md             # To be created by /sp.tasks
```

### Source Code (repository root)

```text
# Single project structure
src/
├── __init__.py
├── main.py              # Entry point
├── config.py            # Configuration (paths)
├── models.py            # Task data class
├── service.py           # Business logic (CRUD)
├── storage.py           # JSON file handling
└── cli.py               # Typer commands

tests/
├── conftest.py
├── test_cli.py          # Integration tests (CLI commands)
└── test_service.py      # Unit tests (Logic)
```

**Structure Decision**: A flat `src/` structure is chosen for simplicity as per Principle V. Separating `storage`, `service`, and `cli` layers ensures modularity (Principle V) and testability (Principle IV).

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |