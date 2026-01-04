from pathlib import Path

# Application name
APP_NAME = "todo-cli"

# Data storage (current directory for simplicity as per plan)
DB_PATH = Path.cwd() / "tasks.json"

# Date format for display
DATE_FORMAT = "%Y-%m-%d %H:%M"
