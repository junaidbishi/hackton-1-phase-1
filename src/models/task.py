"""
Task model representing a single item that needs to be completed.

Attributes:
    id (int): Unique identifier for the task (auto-assigned)
    title (str): Required title of the task
    description (str): Optional description of the task
    completed (bool): Boolean indicating if the task is completed (default False)
"""

class Task:
    def __init__(self, task_id, title, description=None, completed=False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Required title of the task
            description (str, optional): Optional description of the task
            completed (bool, optional): Completion status, defaults to False
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        self.id = task_id
        self.title = title.strip()
        self.description = description
        self.completed = completed

    def __str__(self):
        """String representation of the task."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title}"

    def to_dict(self):
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    def update(self, title=None, description=None):
        """
        Update task attributes.

        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            self.title = title.strip()

        if description is not None:
            self.description = description