def calculate_risk(tasks_left, days_left):
    if tasks_left > 10 and days_left < 10 :
        return "High"
    elif tasks_left > 5 :
        return "Medium"
    else:
        return "Low"

risk = calculate_risk(12,4)
print(f"Level of risk: {risk}")