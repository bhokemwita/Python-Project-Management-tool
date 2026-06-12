import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.project import Project
from models.task import Task


class TestProject:
    def test_add_remove_task(self):
        p = Project('P')
        t = Task('T')
        p.add_task(t)
        assert t in p.tasks
        p.remove_task(t)
        assert t not in p.tasks

    def test_completion(self):
        p = Project('P')
        p.add_task(Task('a'))
        p.add_task(Task('b'))
        assert p.completion_percentage() == 0.0
        p.tasks[0].complete()
        assert p.completion_percentage() == 50.0
