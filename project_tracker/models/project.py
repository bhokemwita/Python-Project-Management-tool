from typing import List, Optional


class Project:
    """Project holds tasks and belongs to a user"""

    def __init__(self, title: str, description: str = '', due_date: Optional[str] = None, user: Optional['User'] = None):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user = user
        self.tasks: List['Task'] = []

    def add_task(self, task: 'Task') -> None:
        if task not in self.tasks:
            self.tasks.append(task)
            task.project = self

    def remove_task(self, task: 'Task') -> None:
        if task in self.tasks:
            self.tasks.remove(task)
            task.project = None

    def completion_percentage(self) -> float:
        if not self.tasks:
            return 0.0
        done = sum(1 for t in self.tasks if t.status == 'complete')
        return (done / len(self.tasks)) * 100.0

    def to_dict(self) -> dict:
        return {
            'title': self.title,
            'description': self.description,
            'due_date': self.due_date,
            'tasks': [t.to_dict() for t in self.tasks]
        }

    @classmethod
    def from_dict(cls, data: dict, user: Optional['User'] = None) -> 'Project':
        p = cls(data['title'], data.get('description', ''), data.get('due_date'), user)
        # tasks loaded later via Task.from_dict
        return p

    def __repr__(self) -> str:
        return f"Project(title='{self.title}')"
