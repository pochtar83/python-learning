project_name = "New website"
tasks_left = 30
days_left = 4

print(f"Project name: {project_name}")

if tasks_left > 20 and days_left < 5:
    print("High risk")
elif tasks_left > 10:
    print("Medium risk")
else:
    print("Low risk")