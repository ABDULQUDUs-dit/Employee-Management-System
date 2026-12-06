
def validate_employee_name(name):
    return bool(name.strip())


def validate_department(department):
    return bool(department.strip())


def validate_employee_id(employee_id):
    try:
        employee_id = int(employee_id)
        return employee_id > 0
    except (ValueError, TypeError):
        return False


def validate_salary(salary):
    try:
        salary = float(salary)
        return salary >= 0
    except (ValueError, TypeError):
        return False


def validate_attendance(status):
    return status.lower().strip() in ["present", "absent"]
