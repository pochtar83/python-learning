from report import save_project_status

def main():
    project_name = "New website"
    tasks_left = int(input("Enter tasks left: "))
    days_left = int(input("Enter days left: "))

    save_project_status(project_name, tasks_left, days_left)
    print("Report generated successfully!")

if __name__ == "__main__":
    main()
