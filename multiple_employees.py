employees = [
    {"name": "Rahul", "age": 25, "salary": 35000, "satisfaction": 4, "left_company": "No"},
    {"name": "Priya", "age": 28, "salary": 40000, "satisfaction": 3, "left_company": "Yes"},
    {"name": "Arjun", "age": 30, "salary": 45000, "satisfaction": 2, "left_company": "Yes"}
]

left_count = 0
stayed_count = 0

for employee in employees:
    if employee["left_company"] == "Yes":
        left_count += 1
    else:
        stayed_count += 1

total_employees = len(employees)
attrition_percentage = (left_count / total_employees) * 100

print("================================")
print("   EMPLOYEE ATTRITION REPORT")
print("================================")
print("Total Employees:", total_employees)
print("Employees Who Left:", left_count)
print("Employees Who Stayed:", stayed_count)
print("Attrition Percentage:", round(attrition_percentage, 2), "%")
print("================================")