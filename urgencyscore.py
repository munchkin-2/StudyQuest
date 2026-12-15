def calculate_deadline_score(days_left):
    if days_left < 0:
        return 100
    elif days_left == 0:
        return 90 
    elif days_left <= 2:
        return 80
    elif days_left <= 5:
        return 60
    elif days_left <= 7:
        return 40
    elif days_left <= 14:
        return 20
    else:
        return 10
def calculate_priority_score(priority):
    if priority.lower() == "high":
        return 30
    elif priority.lower() == "medium":
        return 20
    elif priority.lower() == "low":
        return 10
    else:
        return 0
def  calculate_workload_score(pending_tasks):
    if pending_tasks >= 5:
        return 20
    elif pending_tasks >= 3:
        return 15
    elif pending_tasks >= 1:
        return 10
    else: 
        return 0
def calculate_total_urgency_score(days_left, priority, pending_tasks):

    deadline_score = calculate_deadline_score(days_left)

    priority_score = calculate_priority_score(priority)

    workload_score = calculate_workload_score(pending_tasks)

    total_score = deadline_score + priority_score + workload_score

    return total_score


if __name__ == "__main__":

    score = calculate_total_urgency_score(2, "Low", 5)

    print("Urgency Score:", score)
    if score >= 100:
        print("Welldone! You have done a great job.")
    elif score >= 80:
        print("Good job! Keep on doing well.")
    elif score >= 50:
        print("You are doing well, but there is room for inmprovement.")
    else:
         print("You need to manage your tasks better. GOODLUCK!")