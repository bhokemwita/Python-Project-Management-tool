# Project Tracker (simple junior-style)

A small CLI tool to manage users, projects, and tasks. Keeps data in `data/storage.json`.

Quick start

Install dependencies:

```bash
pip install -r requirements.txt
```

Examples

```bash
# add a user
python main.py add-user --name "Alex" --email "alex@example.com"

# add a project
python main.py add-project --user "Alex" --title "CLI Tool" --desc "Small tool" --due "2024-12-31"

# add a task
python main.py add-task --project "CLI Tool" --title "Implement feature" --assign "Alex"

# list users
python main.py list-users

# complete task
python main.py complete-task --project "CLI Tool" --task-id 1
```

Run tests:

```bash
pytest tests/ -q
```
