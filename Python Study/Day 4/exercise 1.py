tasks = ["Describe","Design", "DevOps", "Frontend", "BackEnd", "Testing"]

tasks.append("Deploy")
tasks.remove("DevOps")

print("\n список задач:")

for value in tasks:
    print(f"- {value}")

print("\n")

print( f"кількість задач: {len(tasks)}")