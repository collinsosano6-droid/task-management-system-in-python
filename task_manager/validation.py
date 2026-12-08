from datetime import datetime, date

DATE_FORMAT = "%Y-%m-%d"


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty")
    if len(title.strip()) > 100:
        raise ValueError("Task title cannot exceed 100 characters")
    return True


def validate_task_description(description):
    if description is not None:
        if not isinstance(description, str):
            raise ValueError("Task description must be a string")
        if len(description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")
    return True


def parse_due_date(due_date):
    """Convert a 'YYYY-MM-DD' string, datetime or date into a date object."""
    if isinstance(due_date, datetime):
        return due_date.date()
    if isinstance(due_date, date):
        return due_date
    if isinstance(due_date, str):
        try:
            return datetime.strptime(due_date.strip(), DATE_FORMAT).date()
        except ValueError:
            raise ValueError("Due date must be a valid date in YYYY-MM-DD format")
    raise ValueError("Due date must be a valid date in YYYY-MM-DD format")


def validate_due_date(due_date):
    if due_date is not None:
        parsed = parse_due_date(due_date)
        if parsed < date.today():
            raise ValueError("Due date cannot be in the past")
    return True