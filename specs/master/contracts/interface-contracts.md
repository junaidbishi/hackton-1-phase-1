# Interface Contracts: Task CRUD Console Application

## Task Management Interface

### Add Task
- **Method**: `add_task(title: str, description: str = None) -> int`
- **Inputs**:
  - `title`: string, required, task title (1-255 chars)
  - `description`: string, optional, task details
- **Output**: integer, the unique ID of the created task
- **Errors**:
  - ValueError if title is empty
- **Side Effects**: Creates new task with completed=False

### View All Tasks
- **Method**: `get_all_tasks() -> List[Dict]`
- **Inputs**: None
- **Output**: List of task dictionaries containing {id, title, description, completed}
- **Errors**: None
- **Side Effects**: None

### View Task by ID
- **Method**: `get_task(task_id: int) -> Dict`
- **Inputs**:
  - `task_id`: integer, unique task identifier
- **Output**: Task dictionary containing {id, title, description, completed}
- **Errors**:
  - ValueError if task_id does not exist
- **Side Effects**: None

### Update Task
- **Method**: `update_task(task_id: int, title: str = None, description: str = None) -> bool`
- **Inputs**:
  - `task_id`: integer, unique task identifier
  - `title`: string, optional, new task title
  - `description`: string, optional, new task description
- **Output**: boolean, True if update successful
- **Errors**:
  - ValueError if task_id does not exist
  - ValueError if title is provided but empty
- **Side Effects**: Modifies existing task properties

### Delete Task
- **Method**: `delete_task(task_id: int) -> bool`
- **Inputs**:
  - `task_id`: integer, unique task identifier
- **Output**: boolean, True if deletion successful
- **Errors**:
  - ValueError if task_id does not exist
- **Side Effects**: Removes task from collection

### Toggle Task Completion
- **Method**: `toggle_task_completion(task_id: int) -> bool`
- **Inputs**:
  - `task_id`: integer, unique task identifier
- **Output**: boolean, True if toggle successful, new completion status
- **Errors**:
  - ValueError if task_id does not exist
- **Side Effects**: Changes completed status from true to false or vice versa

## Console Interface

### Command-Line Interface Methods

#### Add Task Command
- **Command**: `add "task title" ["optional description"]`
- **Input**: Title (required) and description (optional) as command arguments
- **Output**: Success message with assigned task ID or error message
- **Example**: `add "Buy groceries" "Milk, bread, eggs"`

#### List Tasks Command
- **Command**: `list` or `ls`
- **Input**: None
- **Output**: Formatted list of all tasks with ID, title, and completion status
- **Example**: Shows table with ID | Title | Status

#### Update Task Command
- **Command**: `update <task_id> "new title" ["new description"]`
- **Input**: Task ID and new title (required), new description (optional)
- **Output**: Success message or error message
- **Example**: `update 1 "Updated task title" "New description"`

#### Delete Task Command
- **Command**: `delete <task_id>`
- **Input**: Task ID to delete
- **Output**: Success message or error message
- **Example**: `delete 1`

#### Complete Task Command
- **Command**: `complete <task_id>` or `toggle <task_id>`
- **Input**: Task ID to toggle completion status
- **Output**: Success message with new status or error message
- **Example**: `complete 1`

## Error Handling Contract

### Error Types
- **ValueError**: For invalid inputs (e.g., missing title, non-existent task ID)
- **TypeError**: For incorrect data types passed to methods
- **Custom Application Errors**: Specific to task management operations

### Error Format
All errors follow the format:
```
{
  "error": "error_type",
  "message": "descriptive error message",
  "code": "error_code"
}
```