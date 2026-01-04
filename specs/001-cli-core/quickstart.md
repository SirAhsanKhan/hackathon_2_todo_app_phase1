# Quickstart: Core CLI

**Feature**: Core CLI (`001-cli-core`)

## Prerequisites

- Python 3.12+
- `uv` installed (`pip install uv`)

## Setup

1. **Install Dependencies**:
   ```bash
   uv venv
   # On Windows: .venv\Scripts\activate
   # On Mac/Linux: source .venv/bin/activate
   uv pip install typer[all] rich pytest
   ```

2. **Run Application**:
   ```bash
   # Run via module
   python -m todo list
   ```

## Testing

1. **Run Unit Tests**:
   ```bash
   pytest tests/
   ```

2. **Manual Verification**:
   ```bash
   python -m todo add "Test Task"
   python -m todo list
   python -m todo complete 1
   python -m todo delete 1
   ```

## Data Location

Tasks are stored in `tasks.json` in the current working directory (for MVP).
