# Todo App (CLI)

A simple, modern CLI Todo application built with Python, Typer, and Rich.

## Features

- **Add Tasks**: `todo add "Buy Milk" --description "2%"`
- **List Tasks**: `todo list` (See beautiful tables!)
- **Complete Tasks**: `todo complete 1`
- **Delete Tasks**: `todo delete 1`
- **Update Tasks**: `todo update 1 --title "Buy Coffee"`
- **View Details**: `todo view 1`

## Installation

1.  **Clone the repository**
2.  **Install dependencies** (using uv or pip):
    ```bash
    uv sync
    # OR
    pip install .
    ```

## Usage

Run the app using the python module:

```bash
python -m src.main --help
```

Or if installed:

```bash
todo --help
```

## Testing

Run the test suite:

```bash
python -m pytest tests/
```

## Data Storage

Tasks are stored in a `tasks.json` file in your current working directory.
