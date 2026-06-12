# Project Tracker (simple junior-style)

Small CLI to manage users, projects, and tasks. Data stored in `data/storage.json`.

Install:

```bash
pip install -r requirements.txt
```

Run examples:

```bash
python main.py add-user --name "Alex" --email "alex@example.com"
python main.py add-project --user "Alex" --title "CLI Tool"
python main.py add-task --project "CLI Tool" --title "Implement feature"
```

Run tests:

```bash
pytest tests/ -q
```
