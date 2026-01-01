from dataclasses import dataclass

@dataclass
class TodoItem:
    """
    Data model for a single Todo item as per TODO-PHASE1-SPEC-V1.
    """
    id: int
    title: str
    description: str = ""
    is_completed: bool = False

    def __str__(self) -> str:
        status_text = "[DONE]" if self.is_completed else "[TODO]"
        return f"ID: {self.id} | {status_text} | Title: {self.title} | Desc: {self.description if self.description else '...'}"
