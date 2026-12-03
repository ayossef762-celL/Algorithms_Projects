def smart_study_planner(topics, total_hours):
    items = []
    for name, hours, marks in topics:
        ratio = marks / hours
        items.append((ratio, name, hours, marks))
    
    items.sort(reverse=True)
    
    remaining_hours = total_hours
    total_marks = 0
    plan = []
    
    for ratio, name, hours, marks in items:
        if remaining_hours == 0:
            break
        take = min(hours, remaining_hours)
        earned = take * ratio
        total_marks += earned
        remaining_hours -= take
        plan.append((name, take, earned))
        
    return plan, total_marks

topics_list = [
    ("Algorithms", 6, 66),
    ("Database", 5, 50),
    ("OS", 5, 45)
]

study_plan, max_marks = smart_study_planner(topics_list, 10)

for topic, hrs, score in study_plan:
    print(f"{topic}: {hrs} hours -> {score} marks")
print(f"Total Marks: {max_marks}")
