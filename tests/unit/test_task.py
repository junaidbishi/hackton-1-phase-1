"""
Unit tests for the Task model.
"""

import pytest
from src.models.task import Task


def test_task_creation_with_required_fields():
    """Test creating a task with required fields."""
    task = Task(1, "Test Title")
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description is None
    assert task.completed is False


def test_task_creation_with_all_fields():
    """Test creating a task with all fields."""
    task = Task(1, "Test Title", "Test Description", True)
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.completed is True


def test_task_creation_fails_without_title():
    """Test that creating a task without a title raises an error."""
    with pytest.raises(ValueError, match="Title is required and cannot be empty"):
        Task(1, "")


def test_task_creation_fails_with_whitespace_only_title():
    """Test that creating a task with whitespace-only title raises an error."""
    with pytest.raises(ValueError, match="Title is required and cannot be empty"):
        Task(1, "   ")


def test_task_string_representation():
    """Test the string representation of a task."""
    task = Task(1, "Test Title", completed=False)
    assert str(task) == "[O] 1: Test Title"

    task.completed = True
    assert str(task) == "[X] 1: Test Title"


def test_task_to_dict():
    """Test converting a task to dictionary."""
    task = Task(1, "Test Title", "Test Description", True)
    expected_dict = {
        "id": 1,
        "title": "Test Title",
        "description": "Test Description",
        "completed": True
    }
    assert task.to_dict() == expected_dict


def test_task_update():
    """Test updating task fields."""
    task = Task(1, "Original Title", "Original Description", False)

    task.update("New Title", "New Description")
    assert task.title == "New Title"
    assert task.description == "New Description"


def test_task_update_title_only():
    """Test updating only the title of a task."""
    task = Task(1, "Original Title", "Original Description", False)

    task.update(title="New Title")
    assert task.title == "New Title"
    assert task.description == "Original Description"  # Should remain unchanged


def test_task_update_description_only():
    """Test updating only the description of a task."""
    task = Task(1, "Original Title", "Original Description", False)

    task.update(description="New Description")
    assert task.title == "Original Title"  # Should remain unchanged
    assert task.description == "New Description"


def test_task_update_fails_with_empty_title():
    """Test that updating with an empty title raises an error."""
    task = Task(1, "Original Title")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        task.update(title="")


def test_task_update_fails_with_whitespace_only_title():
    """Test that updating with whitespace-only title raises an error."""
    task = Task(1, "Original Title")

    with pytest.raises(ValueError, match="Title cannot be empty"):
        task.update(title="   ")