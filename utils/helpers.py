from typing import List
from rich.console import Console
from tabulate import tabulate

console = Console()


def print_users(users: List['User']):
    if not users:
        console.print('[yellow]No users[/yellow]')
        return
    rows = []
    for u in users:
        rows.append([u.user_id, u.name, u.email, len(u.projects)])
    print(tabulate(rows, headers=['ID', 'Name', 'Email', 'Projects']))


def print_projects(projects: List['Project']):
    if not projects:
        console.print('[yellow]No projects[/yellow]')
        return
    rows = []
    for p in projects:
        rows.append([p.title, p.description or '-', p.due_date or '-', len(p.tasks)])
    print(tabulate(rows, headers=['Title', 'Description', 'Due', 'Tasks']))


def print_tasks(tasks: List['Task']):
    if not tasks:
        console.print('[yellow]No tasks[/yellow]')
        return
    rows = []
    for i, t in enumerate(tasks, 1):
        rows.append([i, t.title, t.assigned_to or '-', t.status])
    print(tabulate(rows, headers=['#', 'Title', 'Assigned', 'Status']))
