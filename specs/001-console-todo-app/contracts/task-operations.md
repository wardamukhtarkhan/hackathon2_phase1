# API Contracts: Console Todo Application

## Task Management Operations

### Create Task
- **Operation**: Create a new task
- **Input**: Title (string, required), Description (string, optional)
- **Output**: Task object with ID, Title, Description, Status, CreatedDate
- **Success**: Task is added to in-memory storage, success message displayed
- **Error**: Validation error if title is empty, error message displayed

### View All Tasks
- **Operation**: Retrieve all tasks in the system
- **Input**: None
- **Output**: List of all Task objects
- **Success**: All tasks displayed with their properties
- **Error**: Message displayed if no tasks exist

### Update Task
- **Operation**: Update an existing task's title or description
- **Input**: Task ID, new Title (optional), new Description (optional)
- **Output**: Updated Task object
- **Success**: Task is updated in storage, success message displayed
- **Error**: Error message if task doesn't exist or validation fails

### Delete Task
- **Operation**: Remove a task from the system
- **Input**: Task ID
- **Output**: Confirmation of deletion
- **Success**: Task is removed from storage, success message displayed
- **Error**: Error message if task doesn't exist

### Mark Task Complete
- **Operation**: Update a task's status to complete
- **Input**: Task ID
- **Output**: Updated Task object
- **Success**: Task status updated to complete, success message displayed
- **Error**: Error message if task doesn't exist

### Mark Task Incomplete
- **Operation**: Update a task's status to incomplete
- **Input**: Task ID
- **Output**: Updated Task object
- **Success**: Task status updated to incomplete, success message displayed
- **Error**: Error message if task doesn't exist

## Validation Contracts

### Input Validation
- Title: Required, max 100 characters, cannot be empty or whitespace only
- Description: Optional, max 500 characters
- Task ID: Must reference an existing task

### Error Handling Contract
- All operations provide clear error messages for invalid inputs
- Operations fail gracefully without crashing the application
- User is informed of success or failure for each operation