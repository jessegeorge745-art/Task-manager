from datetime import datetime
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Shared tasks list
tasks = []


def add_task(title, description, due_date):
    """Validate inputs and add a new task dictionary to the tasks list."""
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    """Mark the task at the given index as complete."""
    if index < 0 or index >= len(tasks):
        print("Invalid task index.")
        return
    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    """Print all tasks that are not yet completed."""
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    for i, task in enumerate(pending):
        print(f"{i + 1}. [{task['due_date']}] {task['title']} - {task['description']}")


def calculate_progress(tasks=tasks):
    """Return the percentage of completed tasks."""
    if not tasks:
        progress = 0
    else:
        completed = sum(1 for t in tasks if t["completed"])
        progress = (completed / len(tasks)) * 100
    return progress