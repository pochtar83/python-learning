project_name = "New website"
task_left = 30
days_left = 5

print(f"Project name: {project_name}")
if task_left > 20 and days_left < 5:
    print("High risks")
elif task_left > 10:
    print("Medium risks")
else:
    print("Low risks")