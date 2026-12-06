
def calculate_salary(basic_salary, bonus):
    return basic_salary + bonus


def update_employee_salary(employee, basic_salary, bonus):
    total_salary = calculate_salary(basic_salary, bonus)
    employee["salary"] = total_salary

    return employee
