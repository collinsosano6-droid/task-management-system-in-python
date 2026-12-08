from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
    parse_due_date,
)

# Sample task provided with the project (added directly, so the
# "no past due dates" rule only applies to tasks added through add_task).
task = {
    "title": "Groceries",
    "description": "Shop at Market Basket for food",
    "due_date": "2024-06-26",
    "completed": True,
}

tasks = [task]


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        return False

    tasks.append({
        "title": title.strip(),
        "description": description,
        "due_date": parse_due_date(due_date).strftime("%Y-%m-%d") if due_date else None,
        "completed": False,
    })
    print("Task added successfully!")
    return True


def mark_task_as_complete(task_id):
    try:
        position = int(task_id)
    except (TypeError, ValueError):
        print("Error: Task ID must be a number.")
        return False

    if position < 1 or position > len(tasks):
        print(f"Error: No task with ID {position}.")
        return False

    selected = tasks[position - 1]
    if selected["completed"]:
        print("Task is already marked as complete.")
        return False

    selected["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks():
    pending = [(i, t) for i, t in enumerate(tasks, start=1) if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return []

    print("Pending tasks:")
    for task_id, t in pending:
        print(f"  ID {task_id}: {t['title']} - {t['description']} (due {t['due_date']})")
    return [t for _, t in pending]


def calculate_progress():
    if not tasks:
        print("Progress: 0.0% (no tasks yet)")
        return 0.0

    completed = sum(1 for t in tasks if t["completed"])
    progress = completed / len(tasks) * 100
    print(f"Progress: {progress:.1f}% ({completed} of {len(tasks)} tasks completed)")
    return progress