<!--
Sync Impact Report:
- Version change: Initial Template -> 1.0.0
- Added Principles: Python Native & Modern Tooling, Spec-Driven Development, CLI First, Test-Driven & Verifiable, Simplicity & Modularity
- Templates requiring updates:
  - .specify/templates/plan-template.md: ✅ Checked (Compatible)
  - .specify/templates/spec-template.md: ✅ Checked (Compatible)
  - .specify/templates/tasks-template.md: ✅ Checked (Compatible)
-->
# Todo App Console Constitution

## Core Principles

### I. Python Native & Modern Tooling
The project is built using the Python ecosystem, specifically utilizing `uv` for fast, reliable dependency and environment management. Code MUST adhere to PEP 8 style guidelines. All dependencies must be explicitly defined in `pyproject.toml`.

### II. Spec-Driven Development (SDD)
All features and changes MUST start with a specification. The `specs/` directory is the single source of truth. No code is written without a corresponding approved plan and task list derived from a spec.

### III. CLI First
The primary interface is the command line. The application MUST support standard streams (stdin, stdout, stderr) for piping and automation. Output should be human-readable by default but support machine-readable formats (like JSON) where appropriate.

### IV. Test-Driven & Verifiable
Testing is non-negotiable. Tests SHOULD be written before implementation (Red-Green-Refactor). Every feature MUST have associated unit and/or integration tests. `pytest` is the standard testing framework.

### V. Simplicity & Modularity
Code should be modular, separating concerns such as storage, logic, and presentation. Follow YAGNI (You Ain't Gonna Need It) - do not over-engineer. The architecture should support future extensions (like a web UI) without rewriting core logic.

## Technical Constraints

### Technology Stack
- **Language**: Python 3.12+
- **Package Manager**: `uv`
- **Testing**: `pytest`
- **Linting/Formatting**: `ruff` (recommended)

## Development Workflow

### Process
1.  **Spec**: Define the feature in `specs/<feature>/spec.md`.
2.  **Plan**: Create an implementation plan in `specs/<feature>/plan.md`.
3.  **Tasks**: Break down into atomic tasks in `specs/<feature>/tasks.md`.
4.  **Implement**: Write code and tests.
5.  **Verify**: Run tests and linters.

## Governance

This Constitution supersedes all other technical practices. Amendments require a documented reasoning and a version bump. All Pull Requests must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04