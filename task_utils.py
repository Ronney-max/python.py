from datetime import datetime
from validation import validate_due_date

# Import validation functions
None
# Define tasks list
tasks = []
# Implement add_task function
def add_task(title, description, due_date):
    due_date = validate_due_date (due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
        "created_at": datetime.now()
    }

    tasks.append(task)
    print("Task added successfully!")
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index< len(tasks):
        print("Task marked as complete!")
    else:
        print("Invalid task index.")    

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = []

    for task in tasks:
        if not task["completed"]:
            pending_tasks.append(task)
    return pending_tasks
        
# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    
    completed_tasks += 1

    progress = (completed_tasks / len (tasks)) * 100
    return progress
