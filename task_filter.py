from datetime import datetime, date

def filter_by_subject(tasks, subject):
    filtered_tasks =[]

    for task in tasks:
        if task["subject"].lower() == subject.lower():
            filtered_tasks.append(task)

    return filtered_tasks

def filter_by_status(tasks, status):
    filtered_tasks = []
    for task in tasks:
        if task["status"].lower() == status.lower():
            filtered_tasks.append(task)
    return filtered_tasks

def get_upcoming_deadlines(tasks):
    today = date.today()
    upcoming_tasks = []
    for task in tasks:
        if task["status"].lower() == "completed":
            continue
        due_date = datetime.strptime(task["due_date"],
                                     "%d-%m-%Y").date()
        if due_date >= today:
            upcoming_tasks.append(task)
            
            upcoming_tasks.sort(
                key=lambda task:
                task["due_date"]
            )
    return upcoming_tasks

def get_overdue_tasks(tasks):
    today = date.today()
    overdue_tasks = []

    for task in tasks:
        if task["status"].lower() == "completed":
            continue

        due_date = datetime.strptime(task["due_date"], 
                                     "%d-%m-%Y").date()
        if due_date < today:
            overdue_tasks.append(task)
    return overdue_tasks