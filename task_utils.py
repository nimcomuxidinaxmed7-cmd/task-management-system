
from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid task title.")
        return

    if not validate_task_description(description):
        print("Invalid task description.")
        return

    if not validate_due_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD.")
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return

    if tasks[index]["completed"]:
        print("Task is already complete.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        (index, task)
        for index, task in enumerate(tasks)
        if not task["completed"]
    ]

    if len(pending_tasks) == 0:
        print("No pending tasks.")
        return

    for index, task in pending_tasks:
        print(f"{index + 1}. {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due date: {task['due_date']}")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0
    else:
        completed_tasks = sum(
            1 for task in tasks if task["completed"]
        )
        progress = (completed_tasks / len(tasks)) * 100

    return progress
