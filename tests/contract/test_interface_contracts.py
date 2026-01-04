"""
Contract tests for the interface contracts defined in the specification.
"""

import pytest
from src.services.todo_app import TodoApp
from src.models.task import Task


def test_add_task_contract():
    """Test the add_task interface contract."""
    app = TodoApp()

    # Test successful task creation
    task_id = app.add_task("Test Title", "Test Description")

    assert isinstance(task_id, int)
    assert task_id > 0
    assert task_id in app.tasks
    assert app.tasks[task_id].title == "Test Title"
    assert app.tasks[task_id].description == "Test Description"
    assert app.tasks[task_id].completed is False


def test_add_task_contract_fails_without_title():
    """Test that add_task raises ValueError when title is empty."""
    app = TodoApp()

    with pytest.raises(ValueError, match="Title is required and cannot be empty"):
        app.add_task("")


def test_get_all_tasks_contract():
    """Test the get_all_tasks interface contract."""
    app = TodoApp()

    # Test with no tasks
    empty_result = app.get_all_tasks()
    assert isinstance(empty_result, list)
    assert len(empty_result) == 0

    # Test with tasks
    task_id_1 = app.add_task("Task 1")
    task_id_2 = app.add_task("Task 2")

    result = app.get_all_tasks()
    assert isinstance(result, list)
    assert len(result) == 2

    # Verify all returned items are Task objects
    for task in result:
        assert isinstance(task, Task)


def test_get_task_contract():
    """Test the get_task interface contract."""
    app = TodoApp()
    task_id = app.add_task("Test Task", "Test Description")

    task = app.get_task(task_id)

    assert isinstance(task, Task)
    assert task.id == task_id
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is False


def test_get_task_contract_fails_for_nonexistent_task():
    """Test that get_task raises ValueError for non-existent task."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.get_task(999)


def test_update_task_contract():
    """Test the update_task interface contract."""
    app = TodoApp()
    task_id = app.add_task("Original Title", "Original Description")

    result = app.update_task(task_id, "New Title", "New Description")

    assert result is True
    assert app.tasks[task_id].title == "New Title"
    assert app.tasks[task_id].description == "New Description"


def test_update_task_contract_fails_for_nonexistent_task():
    """Test that update_task raises ValueError for non-existent task."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.update_task(999, "New Title")


def test_delete_task_contract():
    """Test the delete_task interface contract."""
    app = TodoApp()
    task_id = app.add_task("Test Task")

    result = app.delete_task(task_id)

    assert result is True
    assert task_id not in app.tasks


def test_delete_task_contract_fails_for_nonexistent_task():
    """Test that delete_task raises ValueError for non-existent task."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.delete_task(999)


def test_toggle_task_completion_contract():
    """Test the toggle_task_completion interface contract."""
    app = TodoApp()
    task_id = app.add_task("Test Task")

    # Initially should be False
    assert app.tasks[task_id].completed is False

    # First toggle should make it True
    new_status = app.toggle_task_completion(task_id)
    assert new_status is True
    assert app.tasks[task_id].completed is True

    # Second toggle should make it False
    new_status = app.toggle_task_completion(task_id)
    assert new_status is False
    assert app.tasks[task_id].completed is False


def test_toggle_task_completion_contract_fails_for_nonexistent_task():
    """Test that toggle_task_completion raises ValueError for non-existent task."""
    app = TodoApp()
    app.add_task("Test Task")

    with pytest.raises(ValueError, match="Task with ID 999 does not exist"):
        app.toggle_task_completion(999)