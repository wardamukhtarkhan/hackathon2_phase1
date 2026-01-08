# Data Model: Console Todo Application

## Task Entity

### Properties
- **ID**: Unique identifier (string/UUID) - automatically generated
- **Title**: Task title (string, required, max 100 characters) 
- **Description**: Task description (string, optional, max 500 characters)
- **Status**: Completion status (boolean, default: false)
- **CreatedDate**: Timestamp when task was created (datetime, automatically set)

### Validation Rules
- Title must not be empty or contain only whitespace
- Title must not exceed 100 characters
- Description, if provided, must not exceed 500 characters
- ID must be unique within the application session

### State Transitions
- Status can transition from `false` (incomplete) to `true` (complete)
- Status can transition from `true` (complete) to `false` (incomplete)

## In-Memory Storage Structure

### Task Repository
- **Data Structure**: Dictionary with ID as key and Task object as value
- **Access Pattern**: Direct lookup by ID for O(1) retrieval
- **Iteration**: List of all task IDs for ordered traversal

### Storage Lifecycle
- Tasks are stored only in runtime memory
- All tasks are lost when the application terminates
- No persistence to files or external storage