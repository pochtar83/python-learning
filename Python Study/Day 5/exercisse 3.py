def project_status (tasks_left, days_left):
    if tasks_left > 10 and days_left < 5:
        return  "High risk"

    elif tasks_left > 5:
        return "Medium risk"

    else:
        return "Low risk"

tasks_left = 10
days_left = 5

print( f" level of risks in the project:  {project_status(tasks_left, days_left)}" )