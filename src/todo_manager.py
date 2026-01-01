from typing import List, Optional
from models import TodoItem

class TodoManager:
    """
    Handles in-memory storage and logic for Todo items as per TODO-PHASE1-SPEC-V1.
    """
    def __init__(self) -> None:
        self.todos: List[TodoItem] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> TodoItem:
        """Adds a new task and returns it."""
        if not title.strip():
            raise ValueError("Title cannot be empty.")

        new_todo = TodoItem(
            id=self._next_id,
            title=title.strip(),
            description=description.strip()
        )
        self.todos.append(new_todo)
        self._next_id += 1
        return new_todo

    def get_all_tasks(self) -> List[TodoItem]:
        """Returns the list of all tasks."""
        return self.todos

    def get_task_by_id(self, task_id: int) -> Optional[TodoItem]:
        """Finds a task by ID. Returns None if not found."""
        for todo in self.todos:
            if todo.id == task_id:
                return todo
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Updates task title or description. Returns True if success."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by ID. Returns True if success."""
        task = self.get_task_by_id(task_id)
        if task:
            self.todos.remove(task)
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """Marks a task as complete. Returns True if success."""
        task = self.get_task_by_id(task_id)
        if task:
            task.is_completed = True
            return True
        return False
