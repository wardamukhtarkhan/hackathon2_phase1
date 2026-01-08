# Quickstart Guide: Console Todo Application

## Getting Started

1. Ensure you have Python 3.8+ installed on your system
2. Clone or navigate to the project directory
3. Run the application using: `python src/main.py`
4. The main menu will appear, allowing you to perform all task operations

## Basic Usage

### Creating a Task
1. Select "Create Task" from the main menu
2. Enter the task title (required, max 100 characters)
3. Optionally enter a task description (max 500 characters)
4. The task will be added to your list with "Incomplete" status

### Viewing Tasks
1. Select "View All Tasks" from the main menu
2. All tasks will be displayed with their title, description, and status
3. Tasks are listed in the order they were created

### Updating a Task
1. Select "Update Task" from the main menu
2. Choose the task you want to update
3. Modify the title or description as needed
4. Changes are saved automatically

### Marking Tasks Complete/Incomplete
1. Select "Mark Task Complete" or "Mark Task Incomplete" from the main menu
2. Choose the task you want to update
3. The status will be updated accordingly

### Deleting a Task
1. Select "Delete Task" from the main menu
2. Choose the task you want to delete
3. Confirm the deletion
4. The task will be removed from your list

## Error Handling

- If you enter invalid input, the application will display a clear error message
- The application will not crash on invalid operations
- All operations provide feedback on success or failure