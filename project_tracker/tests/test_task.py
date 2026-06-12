import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.task import Task
from models.task import TaskStatus


def test_task_status():
    t = Task('t1')
    assert t.status == 'pending'
    t.start()
    assert t.status == 'in_progress'
    t.complete()
    assert t.status == 'complete'


def test_invalid_status():
    t = Task('t2')
    with pytest.raises(ValueError):
        t.status = 'not-a-status'
