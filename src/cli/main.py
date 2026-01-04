"""
Command-line interface for the Todo application.

This module provides a CLI for interacting with the TodoApp service.
"""
from src.data.storage import load_tasks, save_tasks

import sys
from src.services.todo_app import TodoApp





def update_task(task_id, title, description=""):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["title"] = title
            task["description"] = description
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully")
            return
        

    print(f"Error: Task with ID {task_id} does not exist")

    



def print_help():
    """Print help information for the CLI."""
    print("Todo App CLI - Available Commands:")
    print("  add \"title\" [\"description\"]    - Add a new task")
    print("  list | ls                      - List all tasks")
    print("  update <id> \"title\" [\"description\"] - Update a task")
    print("  delete <id>                    - Delete a task")
    print("  complete <id> | toggle <id>    - Toggle task completion")
    print("  help                           - Show this help message")


def main():
    """Main entry point for the CLI application."""
    if len(sys.argv) < 2:
        print("Usage: python -m src.cli.main <command> [args...]")
        print("Run 'python -m src.cli.main help' for available commands")
        return

    command = sys.argv[1].lower()
    app = TodoApp()

    try:
        if command == "help":
            print_help()
        elif command == "add":
            if len(sys.argv) < 3:
                print("Error: Title is required for add command")
                return
            title = sys.argv[2]
            description = sys.argv[3] if len(sys.argv) > 3 else None
            task_id = app.add_task(title, description)
            print(f"Task added with ID: {task_id}")
        elif command in ["list", "ls"]:
            tasks = app.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("Task List:")
                for task in tasks:
                    status = "X" if task.completed else "O"
                    desc = f" - {task.description}" if task.description else ""
                    print(f"[{status}] {task.id}: {task.title}{desc}")
        elif command == "update":
            if len(sys.argv) < 4:
                print("Error: Task ID and title are required for update command")
                return
            try:
                task_id = int(sys.argv[2])
                title = sys.argv[3]
                description = sys.argv[4] if len(sys.argv) > 4 else None
                app.update_task(task_id, title, description)
                print(f"Task {task_id} updated successfully")
            except ValueError as e:
                print(f"Error: {e}")
            except IndexError:
                print("Error: Invalid command format for update")
        elif command == "delete":
            if len(sys.argv) < 3:
                print("Error: Task ID is required for delete command")
                return
            try:
                task_id = int(sys.argv[2])
                app.delete_task(task_id)
                print(f"Task {task_id} deleted successfully")
            except ValueError as e:
                print(f"Error: {e}")
        elif command in ["complete", "toggle"]:
            if len(sys.argv) < 3:
                print("Error: Task ID is required for complete/toggle command")
                return
            try:
                task_id = int(sys.argv[2])
                new_status = app.toggle_task_completion(task_id)
                status_str = "completed" if new_status else "incomplete"
                print(f"Task {task_id} marked as {status_str}")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print(f"Unknown command: {command}")
            print("Run 'python -m src.cli.main help' for available commands")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()