with open("tasks.txt", "w") as file:
    for line in range(5):
        file.write(f"this is the task N {line+1} \n")