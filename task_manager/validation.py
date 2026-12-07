from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        print("Error: Task title cannot be empty.")
        return False
    if len(title.strip()) > 100:
        print("Error: Task title cannot exceed 100 characters.")
        return False
    return True

def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        print("Error: Task description cannot be empty.")
        return False
    if len(description.strip()) > 500:
        print("Error: Task description cannot exceed 500 characters.")
        return False
    return True

def validate_due_date(due_date):
    if not isinstance(due_date, str) or not due_date.strip():
        print("Error: Due date cannot be empty.")
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Invalid due date format. Please use YYYY-MM-DD (e.g., 2026-12-31).")
        return False
