from datetime import datetime


def validate_task_title(title):
    """Title must be a non-empty string of at least 3 characters."""
    if not isinstance(title, str) or len(title) < 3:
        raise ValueError("Title must be at least 3 characters long.")
    return True


def validate_task_description(description):
    """Description must be a non-empty string of at least 5 characters."""
    if not isinstance(description, str) or len(description) < 5:
        raise ValueError("Description must be at least 5 characters long.")
    return True


def validate_due_date(due_date):
    """Due date must follow YYYY-MM-DD format."""
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    return True