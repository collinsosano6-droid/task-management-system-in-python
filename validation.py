from datetime import datetime, date

DATE_FORMAT = "%Y-%m-%d"


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be a string")
    if len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty")
    if len(title) > 100:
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
        if len(due_date.strip()) != 10:
            raise ValueError("Due date must be a valid date in YYYY-MM-DD format")
        try:
            return datetime.strptime(due_date.strip(), DATE_FORMAT).date()
        except ValueError:
            raise ValueError("Due date must be a valid date in YYYY-MM-DD format")
    raise ValueError("Due date must be a valid date in YYYY-MM-DD format")


def validate_due_date(due_date):
    # Checks that the date is valid; past dates are allowed.
    if due_date is not None:
        parse_due_date(due_date)
    return True