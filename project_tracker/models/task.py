from typing import Optional
from datetime import datetime
from enum import Enum


class TaskStatus(Enum):
    """Task status enumeration"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETE = "complete"

    @classmethod
    def get_valid_statuses(cls) -> list:
        return [status.value for status in cls]


class Task:
    """Task class for project tasks"""

    def __init__(self, title: str, assigned_to: Optional[str] = None, status: str = "pending", project=None):
        self.title = title
        self.assigned_to = assigned_to
        self._status = status
        self.project = project
        self.created_at = datetime.now()

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str):
        """Set task status with validation"""
        if value not in TaskStatus.get_valid_statuses():
            raise ValueError(f"Invalid status. Must be one of: {TaskStatus.get_valid_statuses()}")
        self._status = value

    def complete(self) -> None:
        """Mark task as complete"""
        self.status = "complete"

    def start(self) -> None:
        """Mark task as in progress"""
        if self.status == "pending":
            self.status = "in_progress"

    def to_dict(self) -> dict:
        """Convert task to dictionary for JSON serialization"""
        return {
            'title': self.title,
            'assigned_to': self.assigned_to,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict, project=None) -> 'Task':
        """Create task from dictionary"""
        task = cls(
            title=data['title'],
            assigned_to=data.get('assigned_to'),
            status=data.get('status', 'pending'),
            project=project
        )

        # Restore created_at if available
        if 'created_at' in data:
            try:
                task.created_at = datetime.fromisoformat(data['created_at'])
            except Exception:
                task.created_at = datetime.now()

        return task

    def __str__(self) -> str:
        status_symbols = {
            'pending': '⏳',
            'in_progress': '🔄',
            'complete': '✅'
        }
        symbol = status_symbols.get(self.status, '❓')
        assigned = f" (Assigned to: {self.assigned_to})" if self.assigned_to else ""
        return f"{symbol} {self.title}{assigned} - Status: {self.status}"

    def __repr__(self) -> str:
        return f"Task(title='{self.title}', status='{self.status}')"
