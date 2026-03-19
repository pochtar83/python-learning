tasks = ["Design", "DevOps", "Frontend", "BackEnd", "Testing"]

print(tasks[0])
print(tasks[-1])

tasks.append("Deploy")
tasks.remove("DevOps")

print(len(tasks))

if "Testing" in tasks:
    print("Testing is plenned")