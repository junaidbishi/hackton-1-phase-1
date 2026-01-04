"""
TodoApp service class managing the collection of tasks.

This class provides CRUD operations for tasks with in-memory storage.
"""

from src.models.task import Task


class TodoApp:
    def __init__(self):
        """Initialize the TodoApp with an empty task list and ID counter."""
        self.tasks = {}
        self.next_id = 1

    def add_task(self, title, description=None):
        """
        Add a new task to the collection.

        Args:
            title (str): Required title of the task
            description (str, optional): Optional description of the task

        Returns:
            int: The ID of the newly created task

        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        task = Task(self.next_id, title, description, completed=False)
        self.tasks[self.next_id] = task
        task_id = self.next_id
        self.next_id += 1
        return task_id

    def get_task(self, task_id):
        """
        Get a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            ValueError: If task with the given ID doesn't exist
        """
        if task_id not in self.tasks:
            raise ValueError(f"Task with ID {task_id} does not exist")
        return self.tasks[task_id]

    def get_all_tasks(self):
        """
        Get all tasks in the collection.

        Returns:
            list: A list of all Task objects
        """
        return list(self.tasks.values())

    def update_task(self, task_id, title=None, description=None):
        """
        Update an existing task.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if update was successful

        Raises:
            ValueError: If task with the given ID doesn't exist
        """
        if task_id not in self.tasks:
            raise ValueError(f"Task with ID {task_id} does not exist")

        self.tasks[task_id].update(title, description)
        return True

    def delete_task(self, task_id):
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if deletion was successful

        Raises:
            ValueError: If task with the given ID doesn't exist
        """
        if task_id not in self.tasks:
            raise ValueError(f"Task with ID {task_id} does not exist")

        del self.tasks[task_id]
        return True

    def toggle_task_completion(self, task_id):
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            bool: True if toggle was successful, new completion status

        Raises:
            ValueError: If task with the given ID doesn't exist
        """
        if task_id not in self.tasks:
            raise ValueError(f"Task with ID {task_id} does not exist")

        task = self.tasks[task_id]
        task.completed = not task.completed
        return task.completed