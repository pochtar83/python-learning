def tasks_left(total_tasks, compleated_tasks):
    tasks_left = total_tasks - compleated_tasks
    return tasks_left

total_tasks = 100
completed_tasks = 75

print(f"Tasks left: {tasks_left(total_tasks, completed_tasks)}")