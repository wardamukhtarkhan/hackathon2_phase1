from typing import Optional
from src.services.task_service import TaskService
from src.models.task import Task
from src.lib.validators import validate_task_title, validate_task_description, validate_task_id, validate_menu_choice

class Menu:
    """
    Console menu interface for the todo application
    """
    
    def __init__(self, task_service: TaskService):
        self.task_service = task_service
    
    def display_main_menu(self):
        """Display the main menu options"""
        print("\n" + "="*40)
        print("         TODO APPLICATION MENU")
        print("="*40)
        print("1. Create a new task")
        print("2. View all tasks")
        print("3. Update task details")
        print("4. Delete a task")
        print("5. Mark task as complete")
        print("6. Mark task as incomplete")
        print("7. Exit")
        print("="*40)
    
    def get_user_choice(self) -> str:
        """Get and validate user's menu choice"""
        while True:
            choice = input("Please select an option (1-7): ").strip()
            if validate_menu_choice(choice, ['1', '2', '3', '4', '5', '6', '7']):
                return choice
            print("Invalid choice. Please enter a number between 1 and 7.")
    
    def create_task_ui(self):
        """UI for creating a new task"""
        print("\n--- Create New Task ---")
        
        while True:
            title = input("Enter task title (required): ").strip()
            if validate_task_title(title):
                break
            print("Invalid title. Title must be 1-100 characters and not empty.")
        
        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if description and not validate_task_description(description):
            print("Description exceeds 500 characters. It will be ignored.")
            description = ""
        
        try:
            task = self.task_service.create_task(title, description if description else None)
            print(f"Task created successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error creating task: {e}")
    
    def view_tasks_ui(self):
        """UI for viewing all tasks"""
        print("\n--- All Tasks ---")
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        for task in tasks:
            status = "✓" if task.status else "○"
            print(f"{status} {task}")
            if task.description:
                print(f"    Description: {task.description}")
    
    def update_task_ui(self):
        """UI for updating task details"""
        print("\n--- Update Task ---")
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks available to update.")
            return
        
        print("Current tasks:")
        for i, task in enumerate(tasks, 1):
            status = "✓" if task.status else "○"
            print(f"{i}. {status} {task}")
        
        try:
            choice = int(input(f"Select task to update (1-{len(tasks)}): ")) - 1
            if 0 <= choice < len(tasks):
                task = tasks[choice]
                print(f"Updating task: {task.title}")
                
                new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
                if new_title and not validate_task_title(new_title):
                    print("Invalid title. Title must be 1-100 characters and not empty.")
                    return
                
                new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
                if new_description and not validate_task_description(new_description):
                    print("Description exceeds 500 characters. Update cancelled.")
                    return
                
                # Prepare update parameters
                update_params = {}
                if new_title:
                    update_params['title'] = new_title
                if new_description:
                    update_params['description'] = new_description
                
                if update_params:
                    updated_task = self.task_service.update_task(task.id, **update_params)
                    if updated_task:
                        print("Task updated successfully.")
                    else:
                        print("Error updating task.")
                else:
                    print("No changes made.")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    def delete_task_ui(self):
        """UI for deleting a task"""
        print("\n--- Delete Task ---")
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks available to delete.")
            return
        
        print("Current tasks:")
        for i, task in enumerate(tasks, 1):
            status = "✓" if task.status else "○"
            print(f"{i}. {status} {task}")
        
        try:
            choice = int(input(f"Select task to delete (1-{len(tasks)}): ")) - 1
            if 0 <= choice < len(tasks):
                task = tasks[choice]
                confirm = input(f"Are you sure you want to delete '{task.title}'? (y/N): ").strip().lower()
                
                if confirm in ['y', 'yes']:
                    if self.task_service.delete_task(task.id):
                        print("Task deleted successfully.")
                    else:
                        print("Error deleting task.")
                else:
                    print("Deletion cancelled.")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    def mark_task_complete_ui(self):
        """UI for marking a task as complete"""
        print("\n--- Mark Task Complete ---")
        self._mark_task_status_ui(True)
    
    def mark_task_incomplete_ui(self):
        """UI for marking a task as incomplete"""
        print("\n--- Mark Task Incomplete ---")
        self._mark_task_status_ui(False)
    
    def _mark_task_status_ui(self, status: bool):
        """Helper method to mark task status"""
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks available.")
            return
        
        # Filter tasks based on desired status
        if status:  # Marking complete
            available_tasks = [task for task in tasks if not task.status]
            action = "complete"
        else:  # Marking incomplete
            available_tasks = [task for task in tasks if task.status]
            action = "incomplete"
        
        if not available_tasks:
            print(f"No tasks available to mark as {action}.")
            return
        
        print(f"Tasks that can be marked as {action}:")
        for i, task in enumerate(available_tasks, 1):
            status_indicator = "✓" if task.status else "○"
            print(f"{i}. {status_indicator} {task}")
        
        try:
            choice = int(input(f"Select task to mark as {action} (1-{len(available_tasks)}): ")) - 1
            if 0 <= choice < len(available_tasks):
                task = available_tasks[choice]
                updated_task = self.task_service.update_task_status(task.id, status)
                if updated_task:
                    print(f"Task marked as {action} successfully.")
                else:
                    print(f"Error marking task as {action}.")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    def display_error(self, error_message: str):
        """Display error message to user"""
        print(f"Error: {error_message}")