
project = {
    "name" : "Official website",
    "tasks_left": 12,
    "days_left": 5
}

project ["risk"] = None

if project ["tasks_left"] > 10 and project ["days_left"] < 5:
    project["risk"] = "High"

elif project ["tasks_left"] > 5:
    project["risk"] = "Medium"

else :
    project["risk"] = "Low"


for key, value in project.items():
    print(f"{key}: {value}")