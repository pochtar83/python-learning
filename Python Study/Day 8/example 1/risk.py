def project_status(tasks_left, days_left):
    if tasks_left > 10 and days_left < 5:
        return "High risk"
    elif tasks_left > 5:
        return "Medium risk"
    else:
        return "Low risk"
print("Risk module loaded")
print(__name__)
