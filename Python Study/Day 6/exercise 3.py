def project_status (tasks_left, days_left):
    if tasks_left > 10 and days_left < 5:
        return  "High risk"

    elif tasks_left > 5:
        return "Medium risk"

    else:
        return "Low risk"

project_name = "New website"
tasks_left = 10
days_left = 5


with open("project_report.txt", "w") as file:
    file.write(f"Project: {project_name} \n")
    file.write(f"Risk level : {project_status (tasks_left, days_left)} \n")

