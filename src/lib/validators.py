def validate_task_title(title: str) -> bool:
    """
    Validate task title: not empty, not just whitespace, max 100 characters
    """
    if not title:
        return False
    if not title.strip():
        return False
    if len(title) > 100:
        return False
    return True

def validate_task_description(description: str) -> bool:
    """
    Validate task description: max 500 characters if provided
    """
    if description and len(description) > 500:
        return False
    return True

def validate_task_id(task_id: str, task_service) -> bool:
    """
    Validate that a task ID exists in the task service
    """
    if not task_id:
        return False
    task = task_service.get_task_by_id(task_id)
    return task is not None

def validate_menu_choice(choice: str, valid_choices: list) -> bool:
    """
    Validate that a menu choice is one of the valid options
    """
    return choice in valid_choices