# Quickstart Guide: Task CRUD Console Application

## Prerequisites

- Python 3.13+ installed on your system
- No additional dependencies required (pure Python standard library)

## Setup

1. **Clone or create the project structure:**
```bash
mkdir todo-app
cd todo-app
mkdir -p src/models src/services src/cli tests/unit tests/contract
touch src/models/__init__.py src/services/__init__.py src/lib/__init__.py
```

2. **Create the main application files:**
   - `src/models/task.py` - Task model class
   - `src/services/todo_app.py` - Main TodoApp service class
   - `src/cli/main.py` - Command-line interface

## Running the Application

1. **Execute the main application:**
```bash
python src/cli/main.py
```

2. **Or run with specific command:**
```bash
python src/cli/main.py add "My first task" "Task description here"
python src/cli/main.py list
python src/cli/main.py complete 1
python src/cli/main.py delete 1
```

## Basic Commands

### Add a new task
```bash
python src/cli/main.py add "Task title" "Optional description"
```

### List all tasks
```bash
python src/cli/main.py list
# or
python src/cli/main.py ls
```

### Update a task
```bash
python src/cli/main.py update 1 "New title" "New description"
```

### Delete a task
```bash
python src/cli/main.py delete 1
```

### Mark task as complete/incomplete
```bash
python src/cli/main.py complete 1
# or toggle status
python src/cli/main.py toggle 1
```

## Development

### Running tests
```bash
# Install pytest if not already available
pip install pytest

# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/unit/test_task.py
```

### Key Classes Overview

- **Task** (`src/models/task.py`): Represents a single task with id, title, description, and completion status
- **TodoApp** (`src/services/todo_app.py`): Main application class managing the collection of tasks
- **Main CLI** (`src/cli/main.py`): Command-line interface handling user input and displaying output

## Architecture Summary

The application follows a simple MVC-like pattern:
- **Models** (`src/models/`): Handle data structures and validation
- **Services** (`src/services/`): Handle business logic and data operations
- **CLI** (`src/cli/`): Handle user interface and command parsing
- **Tests** (`tests/`): Unit and contract tests for all components