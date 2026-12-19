from urgencyscore import calculate_total_urgency_score
def rank_tasks(tasks):
    pending_tasks = []
    for task in tasks:
        if task["status"].lower() == "completed":
            continue 
        score = calculate_total_urgency_score(
            task["days_left"],
            task["priority"],
            task["pending_tasks"]
        )

        pending_tasks.append({
            "name": task["name"],
            "urgency_score": score,
            "days_left":
            task["days_left"],
            "priority":task["priority"],
        })

    ranked_tasks = sorted(
        pending_tasks,
        key=lambda task: (
            -task["urgency_score"], task["days_left"]
        )
    )
    return ranked_tasks