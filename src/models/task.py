import uuid
from datetime import datetime
from typing import Optional

class Task:
    """
    Represents a to-do item with properties: ID, Title, Description, Status, CreatedDate
    """
    
    def __init__(self, title: str, description: Optional[str] = None, status: bool = False):
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        
        if len(title) > 100:
            raise ValueError("Title must not exceed 100 characters")
        
        if description and len(description) > 500:
            raise ValueError("Description must not exceed 500 characters")
        
        self.id = str(uuid.uuid4())
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.status = status  # False = incomplete, True = complete
        self.created_date = datetime.now()
    
    def to_dict(self):
        """Convert task to dictionary representation"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_date": self.created_date.isoformat()
        }
    
    def __str__(self):
        """String representation of the task"""
        status_str = "Complete" if self.status else "Incomplete"
        return f"[{self.id}] {self.title} - {status_str}"