import json
import os

DATA_FILE = os.path.join("data", "tasks.json")


def load_tasks():
    """Load tasks from JSON file. Returns empty list if file missing/corrupt."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Warning: data file unreadable, starting with empty list.")
        return []


def save_tasks(tasks):
    """Save task list to JSON file."""
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)