import json
from pathlib import Path
from typing import List
from src.models import Task

class JSONStorage:
    def __init__(self, file_path: Path):
        self.file_path = file_path

    def _ensure_file(self):
        if not self.file_path.exists():
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump([], f)

    def load_tasks(self) -> List[Task]:
        self._ensure_file()
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [Task.from_dict(item) for item in data]
        except json.JSONDecodeError:
            return []

    def save_tasks(self, tasks: List[Task]) -> None:
        data = [task.to_dict() for task in tasks]
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
