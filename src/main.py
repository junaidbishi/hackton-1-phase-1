from src.data.storage import load_tasks, save_tasks

# -------------------------
# Function to update a task
# -------------------------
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


# -------------------------
# Command handler example
# -------------------------
def main():
    import sys
    args = sys.argv[1:]  # get command-line args

    if not args:
        print("Usage: python -m src.cli.main <command> [args...]")
        return

    command = args[0]
    args = args[1:]  # remaining arguments

    # -------------------------
    # UPDATE COMMAND
    # -------------------------
    if command == "update":
        if len(args) < 2:
            print('Usage: update <id> "title" ["description"]')
            return

        try:
            task_id = int(args[0])
        except ValueError:
            print("Error: Task ID must be a number")
            return

        title = args[1]
        description = args[2] if len(args) > 2 else ""

        update_task(task_id, title, description)

    # -------------------------
    # other commands (add, list, delete, etc.)
    # -------------------------
    elif command == "add":
        # your add logic here
        pass
    elif command in ("list", "ls"):
        # your list logic here
        pass
    elif command == "delete":
        # your delete logic here
        pass
    else:
        print(f"Unknown command: {command}")
        print("Run 'python -m src.cli.main help' for available commands")


# -------------------------
# Run main
# -------------------------
if __name__ == "__main__":
    main()
