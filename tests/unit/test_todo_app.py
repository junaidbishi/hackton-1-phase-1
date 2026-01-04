"""
Unit tests for the TodoApp service.
"""

import pytest
from src.services.todo_app import TodoApp
from src.models.task import Task


def test_add_task_with_valid_title():
    """Test adding a task with a valid title creates task with unique ID."""
    app = TodoApp()
    task_id = app.add_task("Test Task")

    assert task_id == 1
    assert len(app.tasks) == 1
    assert 1 in app.tasks
    assert app.tasks[1].title == "Test Task"
    assert app.tasks[1].completed is False


def test_add_task_fails_without_title():
    """Test that adding a task without title raises appropriate error."""
    app = TodoApp()

    with pytest.raises(ValueError, match="Title is required and cannot be empty"):
        app.add_task("")


def test_add_task_assigns_unique_ids():
    """Test that multiple tasks get unique IDs."""
    app = TodoApp()
    id1 = app.add_task("First Task")
    id2 = app.add_task("Second Task")
    id3 = app.add_task("Third Task")

    assert id1 == 1
    assert id2 == 2
    assert id3 == 3
    assert len(app.tasks) == 3


def test_get_all_tasks_empty_list():
    """Test that get_all_tasks returns empty list when no tasks exist."""
    app = TodoApp()
    tasks = app.get_all_tasks()

    assert tasks == []


def test_get_all_tasks_with_tasks():
    """Test that get_all_tasks returns all tasks when tasks exist."""
    app = TodoApp()
    app.add_task("Task 1")
    app.add_task("Task 2")
    app.add_task("Task 3")

    tasks = app.get_all_tasks()
    assert len(tasks) == 3
    titles = [task.title for task in tasks]
    assert "Task 1" in titles
    assert "Task 2" in titles
    assert "Task 3" in titles


def test_get_task_by_id():
    """Test getting a specific task by ID."""
    app = TodoApp()
    task_id = app.add_task("Test Task", "Test Description")

    task = app.get_task(task_id)

    assert isinstance(task, Task)
    assert task.id == task_id
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is False


def test_get_task_by_id_fails_for_nonexistent_task():
    """Test that getting a non-existent task raises appropriate error."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.get_task(999)


def test_update_task_details():
    """Test updating task details successfully changes values."""
    app = TodoApp()
    task_id = app.add_task("Original Title", "Original Description")

    result = app.update_task(task_id, "New Title", "New Description")

    assert result is True
    assert app.tasks[task_id].title == "New Title"
    assert app.tasks[task_id].description == "New Description"


def test_update_task_fails_for_nonexistent_task():
    """Test that updating a non-existent task raises appropriate error."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.update_task(999, "New Title")


def test_update_task_title_only():
    """Test updating only the title of a task."""
    app = TodoApp()
    task_id = app.add_task("Original Title", "Original Description")

    result = app.update_task(task_id, title="New Title")

    assert result is True
    assert app.tasks[task_id].title == "New Title"
    assert app.tasks[task_id].description == "Original Description"  # Should remain unchanged


def test_update_task_description_only():
    """Test updating only the description of a task."""
    app = TodoApp()
    task_id = app.add_task("Original Title", "Original Description")

    result = app.update_task(task_id, description="New Description")

    assert result is True
    assert app.tasks[task_id].title == "Original Title"  # Should remain unchanged
    assert app.tasks[task_id].description == "New Description"


def test_update_task_fails_with_empty_title():
    """Test that updating with an empty title raises appropriate error."""
    app = TodoApp()
    task_id = app.add_task("Original Title")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        app.update_task(task_id, title="")


def test_delete_task_removes_task():
    """Test that deleting a task successfully removes it from the system."""
    app = TodoApp()
    task_id = app.add_task("Test Task")
    initial_count = len(app.tasks)

    result = app.delete_task(task_id)

    assert result is True
    assert len(app.tasks) == initial_count - 1
    assert task_id not in app.tasks


def test_delete_task_fails_for_nonexistent_task():
    """Test that deleting a non-existent task raises appropriate error."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.delete_task(999)


def test_toggle_completion_changes_status_from_false_to_true():
    """Test that toggling completion changes status from false to true."""
    app = TodoApp()
    task_id = app.add_task("Test Task")
    # Ensure task is initially not completed
    assert app.tasks[task_id].completed is False

    new_status = app.toggle_task_completion(task_id)

    assert new_status is True
    assert app.tasks[task_id].completed is True


def test_toggle_completion_changes_status_from_true_to_false():
    """Test that toggling completion changes status from true to false."""
    app = TodoApp()
    task_id = app.add_task("Test Task")
    # First toggle to make it true
    app.toggle_task_completion(task_id)
    assert app.tasks[task_id].completed is True

    # Second toggle to make it false
    new_status = app.toggle_task_completion(task_id)

    assert new_status is False
    assert app.tasks[task_id].completed is False


def test_toggle_completion_fails_for_nonexistent_task():
    """Test that toggling completion for non-existent task raises appropriate error."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.toggle_task_completion(999)