
while True:
    try:
            tasks_left = int(input("Enter tasks left: "))
            days_left = int(input("Enter days left: "))
            break
    except ValueError:
        print("Try again")