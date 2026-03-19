with open("tasks.txt", "r") as file:
    for line in file:
        print(f"- {line.strip()}")