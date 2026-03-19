from risk import project_status

def save_project_status(name, tasks_left, days_left):
    risk = project_status(tasks_left, days_left)
    try:
        with open("project_report.txt", "w") as file:
            file.write(f"Project: {name}\n")
            file.write(f"Risk level: {risk}\n")

    except OSError:
        print("Error writing to file")