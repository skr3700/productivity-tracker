from datetime import datetime

CATEGORIES = ["Study", "Work", "Personal", "Health"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "Completed"]


def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1


def validate_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def add_task(tasks, title, category, priority, due_date):
    title = title.strip()
    if not title:
        raise ValueError("Title cannot be empty.")
    if len(title) > 100:
        raise ValueError("Title too long (max 100 characters).")
    if category not in CATEGORIES:
        raise ValueError(f"Category must be one of {CATEGORIES}.")
    if priority not in PRIORITIES:
        raise ValueError(f"Priority must be one of {PRIORITIES}.")
    due_date = validate_date(due_date)

    task = {
        "id": next_id(tasks),
        "title": title,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d"),
        "completed_at": None,
    }
    tasks.append(task)
    return task


def find_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise KeyError(f"No task found with ID {task_id}.")


def update_task(tasks, task_id, **changes):
    task = find_task(tasks, task_id)
    for key, value in changes.items():
        if value is None or value == "":
            continue
        if key == "category" and value not in CATEGORIES:
            raise ValueError(f"Category must be one of {CATEGORIES}.")
        if key == "priority" and value not in PRIORITIES:
            raise ValueError(f"Priority must be one of {PRIORITIES}.")
        if key == "status" and value not in STATUSES:
            raise ValueError(f"Status must be one of {STATUSES}.")
        if key == "due_date":
            value = validate_date(value)
        task[key] = value
    if task["status"] == "Completed" and not task["completed_at"]:
        task["completed_at"] = datetime.now().strftime("%Y-%m-%d")
    elif task["status"] == "Pending":
        task["completed_at"] = None
    return task


def delete_task(tasks, task_id):
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


def search_tasks(tasks, keyword):
    keyword = keyword.strip().lower()
    if not keyword:
        raise ValueError("Search keyword cannot be empty.")
    return [t for t in tasks
            if keyword in t["title"].lower() or keyword in t["category"].lower()]


def display_tasks(tasks):
    if not tasks:
        print("No tasks to show.")
        return
    print(f"\n{'ID':<4}{'Title':<30}{'Category':<10}{'Priority':<9}{'Due':<12}{'Status'}")
    print("-" * 75)
    for t in tasks:
        print(f"{t['id']:<4}{t['title'][:28]:<30}{t['category']:<10}"
              f"{t['priority']:<9}{t['due_date']:<12}{t['status']}")