import json
import os
from typing import List
from models.user import User
from models.project import Project
from models.task import Task


class StorageManager:
    def __init__(self, filename: str = 'data/storage.json'):
        self.filename = filename
        self._ensure_dir()

    def _ensure_dir(self):
        d = os.path.dirname(self.filename)
        if d and not os.path.exists(d):
            os.makedirs(d)

    def save(self, users: List[User]) -> bool:
        try:
            payload = {'users': [u.to_dict() for u in users]}
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(payload, f, indent=2)
            return True
        except Exception as e:
            print('Save error:', e)
            return False

    def load(self) -> List[User]:
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception:
            return []

        users: List[User] = []
        for udata in data.get('users', []):
            try:
                user = User.from_dict(udata)
                # load projects
                for pdata in udata.get('projects', []):
                    proj = Project.from_dict(pdata, user)
                    user.add_project(proj)
                    # load tasks
                    for tdata in pdata.get('tasks', []):
                        t = Task.from_dict(tdata, proj)
                        proj.add_task(t)
                users.append(user)
            except Exception as e:
                print('Load user error:', e)
        # set class list
        User._all_users = users
        return users
