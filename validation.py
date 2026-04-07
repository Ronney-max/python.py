from datetime import datetime

def validate_task_title(title):
    if len(title.script()) == 0:
        raise ValueError

def validate_task_description(description):
    if len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    return description

def validate_due_date(due_date):
    try:
        due_date_obj = datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")

    if due_date_obj < datetime.now():
        raise ValueError("Due date cannot be in the past.")

    return due_date