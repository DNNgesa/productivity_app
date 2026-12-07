from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as e:
        print(f"Error: {e}")
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True

# Implement mark_task_as_complete function (1-based index for user input)
def mark_task_as_complete(index, tasks=tasks):
    idx = index - 1
    if not isinstance(index, int) or idx < 0 or idx >= len(tasks):
        print("Error: Invalid task index.")
        return False

    tasks[idx]["completed"] = True
    print("Task marked as complete!")
    return True

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [
        (i, task)
        for i, task in enumerate(tasks, start=1)
        if not task.get("completed", False)
    ]
    if not pending:
        print("No pending tasks!")
        return []

    print("\n--- Pending Tasks ---")
    for i, task in pending:
        print(f"{i}. {task['title']} (Due: {task['due_date']}) - {task['description']}")
    return [task for _, task in pending]

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0.0
    completed_count = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_count / len(tasks)) * 100
    return progress
