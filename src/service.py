from typing import List, Optional
from datetime import datetime, timezone
from src.models import Task, TaskStatus
from src.storage import JSONStorage

class TodoService:
    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        tasks = self.storage.load_tasks()
        new_id = max([t.id for t in tasks], default=0) + 1
        new_task = Task(id=new_id, title=title, description=description)
        tasks.append(new_task)
        self.storage.save_tasks(tasks)
        return new_task

    def list_tasks(self, status: Optional[TaskStatus] = None) -> List[Task]:
        tasks = self.storage.load_tasks()
        if status:
            return [t for t in tasks if t.status == status]
        return tasks

    def get_task(self, task_id: int) -> Optional[Task]:
        tasks = self.storage.load_tasks()
        for task in tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id: int) -> Optional[Task]:
        tasks = self.storage.load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.status = TaskStatus.DONE
                task.updated_at = datetime.now(timezone.utc).isoformat()
                self.storage.save_tasks(tasks)
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        tasks = self.storage.load_tasks()
        new_tasks = [t for t in tasks if t.id != task_id]
        if len(new_tasks) < len(tasks):
            self.storage.save_tasks(new_tasks)
            return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        tasks = self.storage.load_tasks()
        for task in tasks:
            if task.id == task_id:
                if title:
                    task.title = title
                if description:
                    task.description = description
                task.updated_at = datetime.now(timezone.utc).isoformat()
                self.storage.save_tasks(tasks)
                return task
        return None
