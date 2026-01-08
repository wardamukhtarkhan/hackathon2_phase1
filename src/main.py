import sys
import os
# Add the project root directory to the path so imports work correctly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.services.task_service import TaskService
from src.cli.menu import Menu

def main():
    """Main application entry point"""
    print("Welcome to the Todo Application!")
    
    # Initialize services
    task_service = TaskService()
    menu = Menu(task_service)
    
    while True:
        try:
            # Display main menu
            menu.display_main_menu()
            
            # Get user choice
            choice = menu.get_user_choice()
            
            # Execute selected option
            if choice == '1':
                menu.create_task_ui()
            elif choice == '2':
                menu.view_tasks_ui()
            elif choice == '3':
                menu.update_task_ui()
            elif choice == '4':
                menu.delete_task_ui()
            elif choice == '5':
                menu.mark_task_complete_ui()
            elif choice == '6':
                menu.mark_task_incomplete_ui()
            elif choice == '7':
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                menu.display_error("Invalid menu option selected.")
                
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
            break
        except Exception as e:
            menu.display_error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()