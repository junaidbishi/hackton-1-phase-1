# Data Model: Task CRUD Implementation

## Entity: Task

### Fields
- **id**: integer (auto-assigned, unique, required)
  - Auto-incrementing identifier assigned when task is created
  - Primary identifier for the task
  - Cannot be modified after creation

- **title**: string (required)
  - Required field containing the task title
  - Minimum length: 1 character
  - Maximum length: 255 characters (practical limit)

- **description**: string (optional)
  - Optional field containing additional task details
  - Can be empty or null
  - Maximum length: 1000 characters (practical limit)

- **completed**: boolean (default: false)
  - Indicates whether the task is completed
  - Default value: false when task is created
  - Can be toggled between true/false

### Validation Rules
1. **Title Required**: Task must have a non-empty title
2. **Unique ID**: Each task must have a unique integer ID
3. **ID Assignment**: ID must be auto-assigned by the system
4. **Default Status**: New tasks default to completed=false

### State Transitions
- **Created**: New task with completed=false
- **Updated**: Task details modified (title, description)
- **Completed**: Task status toggled to completed=true
- **Reopened**: Task status toggled back to completed=false
- **Deleted**: Task removed from the system

## Entity: Task List

### Fields
- **tasks**: List[Task] (collection of Task entities)
  - Maintains all tasks in the system
  - Provides methods to manipulate individual tasks

### Operations
- **Add Task**: Create new task and add to collection
- **Get All Tasks**: Retrieve entire collection
- **Get Task by ID**: Retrieve specific task
- **Update Task**: Modify existing task
- **Delete Task**: Remove task from collection
- **Toggle Completion**: Change completed status of task