project = {
    "name": "Website",
    "buget": 15000,
    "days_left": 10,
    "status":"active"
}

print(project["name"] )

project["name"] = "New Website"
print(project["name"] )

project["manager"] = "Yurii"

for key in project:
    print(key)


for key, value in project.items():
    print(f" {key}: {value}")