from typing import List, Optional
from src.models.task import Task

class TaskService:
    """
    Service class to manage tasks with in-memory storage
    """
    
    def __init__(self):
        self._tasks = {}  # Dictionary with ID as key and Task object as value
    
    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """Create a new task and add it to in-memory storage"""
        task = Task(title, description)
        self._tasks[task.id] = task
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks from in-memory storage"""
        return list(self._tasks.values())
    
    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """Retrieve a specific task by ID"""
        return self._tasks.get(task_id)
    
    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """Update an existing task's title or description"""
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty or contain only whitespace")
            if len(title) > 100:
                raise ValueError("Title must not exceed 100 characters")
            task.title = title.strip()
        
        if description is not None:
            if len(description) > 500:
                raise ValueError("Description must not exceed 500 characters")
            task.description = description.strip()
        
        return task
    
    def update_task_status(self, task_id: str, status: bool) -> Optional[Task]:
        """Update a task's completion status"""
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        task.status = status
        return task
    
    def delete_task(self, task_id: str) -> bool:
        """Remove a task from in-memory storage"""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False