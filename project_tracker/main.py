#!/usr/bin/env python3
import argparse
import sys
from utils.storage import StorageManager
from utils.helpers import console, print_users, print_projects, print_tasks
from models.user import User
from models.project import Project
from models.task import Task


class CLI:
    def __init__(self):
        self.storage = StorageManager()
        self.users = self.storage.load()

    def save(self):
        self.storage.save(self.users)

    def run(self):
        parser = argparse.ArgumentParser(description='Simple Project Tracker')
        sub = parser.add_subparsers(dest='cmd')

        # users
        a = sub.add_parser('add-user')
        a.add_argument('--name', required=True)
        a.add_argument('--email', required=True)

        sub.add_parser('list-users')
        d = sub.add_parser('delete-user')
        d.add_argument('--name', required=True)
        d.add_argument('--force', action='store_true')

        # projects
        ap = sub.add_parser('add-project')
        ap.add_argument('--user', required=True)
        ap.add_argument('--title', required=True)
        ap.add_argument('--desc', default='')
        ap.add_argument('--due', default=None)

        sub.add_parser('list-projects')
        dp = sub.add_parser('delete-project')
        dp.add_argument('--user', required=True)
        dp.add_argument('--title', required=True)

        # tasks
        at = sub.add_parser('add-task')
        at.add_argument('--project', required=True)
        at.add_argument('--title', required=True)
        at.add_argument('--assign')

        sub.add_parser('list-tasks')
        ct = sub.add_parser('complete-task')
        ct.add_argument('--project', required=True)
        ct.add_argument('--task-id', type=int, required=True)

        args = parser.parse_args()
        if not args.cmd:
            parser.print_help()
            return

        cmd = args.cmd
        if cmd == 'add-user':
            if User.find_by_name(args.name):
                console.print(f"User {args.name} exists")
                return
            try:
                u = User(args.name, args.email)
                self.users.append(u)
                User._all_users = self.users
                self.save()
                console.print(f"Added user {args.name}")
            except ValueError as e:
                console.print(f"Error: {e}")

        elif cmd == 'list-users':
            print_users(self.users)

        elif cmd == 'delete-user':
            u = User.find_by_name(args.name)
            if not u:
                console.print('User not found')
                return
            if not args.force:
                ok = input(f"Delete {args.name}? [y/N]: ")
                if ok.lower() != 'y':
                    console.print('Cancelled')
                    return
            self.users.remove(u)
            User._all_users = self.users
            self.save()
            console.print('Deleted')

        elif cmd == 'add-project':
            u = User.find_by_name(args.user)
            if not u:
                console.print('User not found')
                return
            # prevent duplicate
            for p in u.projects:
                if p.title == args.title:
                    console.print('Project exists')
                    return
            p = Project(args.title, args.desc, args.due, u)
            u.add_project(p)
            self.save()
            console.print('Project added')

        elif cmd == 'list-projects':
            allp = []
            for u in self.users:
                allp.extend(u.projects)
            print_projects(allp)

        elif cmd == 'delete-project':
            u = User.find_by_name(args.user)
            if not u:
                console.print('User not found')
                return
            proj = None
            for p in u.projects:
                if p.title == args.title:
                    proj = p
                    break
            if not proj:
                console.print('Project not found')
                return
            ok = input(f"Delete project {args.title}? [y/N]: ")
            if ok.lower() != 'y':
                console.print('Cancelled')
                return
            u.remove_project(proj)
            self.save()
            console.print('Project deleted')

        elif cmd == 'add-task':
            # find project by title across users
            proj = None
            for u in self.users:
                for p in u.projects:
                    if p.title == args.project:
                        proj = p
                        break
                if proj:
                    break
            if not proj:
                console.print('Project not found')
                return
            t = Task(args.title, args.assign)
            proj.add_task(t)
            self.save()
            console.print('Task added')

        elif cmd == 'list-tasks':
            all_tasks = []
            for u in self.users:
                for p in u.projects:
                    all_tasks.extend(p.tasks)
            print_tasks(all_tasks)

        elif cmd == 'complete-task':
            proj = None
            for u in self.users:
                for p in u.projects:
                    if p.title == args.project:
                        proj = p
                        break
                if proj:
                    break
            if not proj:
                console.print('Project not found')
                return
            if args.task_id < 1 or args.task_id > len(proj.tasks):
                console.print('Invalid task id')
                return
            t = proj.tasks[args.task_id - 1]
            t.complete()
            self.save()
            console.print('Task completed')


def main():
    CLI().run()


if __name__ == '__main__':
    main()
