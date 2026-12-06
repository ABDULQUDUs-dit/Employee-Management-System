
def register_employee(employee_name, department, employee_id):
    employee = {
        "employee_name": employee_name,
        "department": department,
        "employee_id": employee_id,
        "salary": 0,
        "attendance_status": "Not recorded"
    }

    return employee


def add_employee(employees, employee):
    employee_id = str(employee["employee_id"])

    if employee_id in employees:
        return False

    employees[employee_id] = employee

    return True


def search_employee(employees, employee_id):
    return employees.get(str(employee_id))


def delete_employee(employees, employee_id):
    employee_id = str(employee_id)

    if employee_id not in employees:
        return False

    del employees[employee_id]
    return True
