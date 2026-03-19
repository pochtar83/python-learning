from report import save_project_status

def main():
    project_name = "New website"

    try:
        tasks_left = int(input("Enter tasks left: "))
        days_left = int(input("Enter days left: "))
    except ValueError:
        print("Invalid input! Please enter numeric values.")
        return

    save_project_status(project_name, tasks_left, days_left)
    print("Report generated successfully!")

if __name__ == "__main__":
    main()