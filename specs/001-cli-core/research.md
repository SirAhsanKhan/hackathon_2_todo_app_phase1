# Research: Core CLI

**Feature**: Core CLI (`001-cli-core`)
**Date**: 2026-01-04
**Status**: Complete

## Decisions & Rationale

### 1. CLI Framework: Typer
- **Decision**: Use `Typer`.
- **Rationale**: 
  - Modern, type-hint based (matches Principle I: Python Native).
  - Excellent developer experience and automatic help generation.
  - Fewer boilerplate lines than `argparse` or `click`.
- **Alternatives Considered**: 
  - `argparse` (Standard lib but verbose).
  - `click` (Powerful but less "Pythonic" with decorators vs type hints).

### 2. Output Formatting: Rich
- **Decision**: Use `Rich`.
- **Rationale**: 
  - Provides beautiful, out-of-the-box tables for `todo list`.
  - Easy coloring for status indicators (green checkmarks, etc.).
  - Good progress bars/spinners if needed later.
- **Alternatives Considered**: 
  - `tabulate` (Good for tables, less feature-rich for general UI).
  - Manual string formatting (Too error-prone).

### 3. Storage: Local JSON
- **Decision**: Use `json` (Standard Library).
- **Rationale**:
  - Zero external dependencies.
  - Human-readable/editable (matches Principle V: Simplicity).
  - Sufficient for <1000 tasks (Performance goal met).
- **Alternatives Considered**:
  - `sqlite3` (Better for concurrent access/complex queries, but overkill for MVP).
  - `CSV` (Harder to handle nested data if descriptions get complex).

## Outstanding Clarifications
- None. Tech stack is locked per Constitution and Spec.
