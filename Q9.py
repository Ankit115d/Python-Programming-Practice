employees = {
    "Anil": 30000,
    "Rahul": 45000,
    "Sneha": 25000,
    "Kiran": 50000,
    "Priya": 35000
}

highest_salary = 0
lowest_salary = float('inf')
total_salary = 0

highest_employee = ""
lowest_employee = ""

for name, salary in employees.items():

    total_salary += salary

    if salary > highest_salary:
        highest_salary = salary
        highest_employee = name

    if salary < lowest_salary:
        lowest_salary = salary
        lowest_employee = name

average_salary = total_salary / len(employees)

print("Highest paid:", highest_employee, highest_salary)
print("Lowest paid:", lowest_employee, lowest_salary)
print("Average salary:", average_salary)