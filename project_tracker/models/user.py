from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from project_tracker.models.project import Project
    from project_tracker.models.task import Task


class Person:
    """Simple base class for a person"""

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"


class User(Person):
    """User owning projects"""

    _all_users: List['User'] = []
    _next_id = 1

    def __init__(self, name: str, email: str, user_id: Optional[int] = None):
        super().__init__(name, email)
        self.user_id = user_id if user_id is not None else User._next_id
        if user_id is None:
            User._next_id += 1
        self.projects: List['Project'] = []

        # basic email validation
        if '@' not in self.email:
            raise ValueError('Invalid email')

    def add_project(self, project: 'Project') -> None:
        if project not in self.projects:
            self.projects.append(project)
            project.user = self

    def remove_project(self, project: 'Project') -> None:
        if project in self.projects:
            self.projects.remove(project)
            project.user = None

    def get_active_tasks(self) -> List['Task']:
        tasks = []
        for p in self.projects:
            for t in p.tasks:
                if t.status != 'complete':
                    tasks.append(t)
        return tasks

    def to_dict(self) -> dict:
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'projects': [p.to_dict() for p in self.projects]
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        user = cls(data['name'], data['email'], user_id=data.get('user_id'))
        # projects loaded later by Project.from_dict
        return user

    @classmethod
    def all_users(cls) -> List['User']:
        return cls._all_users

    @classmethod
    def find_by_name(cls, name: str) -> Optional['User']:
        for u in cls._all_users:
            if u.name.lower() == name.lower():
                return u
        return None

    @classmethod
    def find_by_id(cls, user_id: int) -> Optional['User']:
        for u in cls._all_users:
            if u.user_id == user_id:
                return u
        return None

    def __repr__(self) -> str:
        return f"User(id={self.user_id}, name='{self.name}')"
