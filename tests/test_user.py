import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.user import User
from models.project import Project
from models.task import Task


class TestUser:
    def setup_method(self):
        User._all_users = []
        User._next_id = 1

    def test_create_user(self):
        u = User('A', 'a@example.com')
        assert u.name == 'A'
        assert u.user_id == 1

    def test_invalid_email(self):
        with pytest.raises(ValueError):
            User('B', 'invalid')

    def test_add_project(self):
        u = User('A', 'a@example.com')
        p = Project('P')
        u.add_project(p)
        assert p in u.projects

    def test_get_active_tasks(self):
        u = User('A', 'a@example.com')
        p = Project('P')
        u.add_project(p)
        t1 = Task('t1')
        t2 = Task('t2')
        t2.complete()
        p.add_task(t1)
        p.add_task(t2)
        active = u.get_active_tasks()
        assert t1 in active and t2 not in active
