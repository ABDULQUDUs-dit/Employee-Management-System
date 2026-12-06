
from employees import (
    register_employee,
    add_employee,
    search_employee,
    delete_employee,
    update_employee_salary,
    mark_attendance,
    validate_employee_name,
    validate_department,
    validate_employee_id,
    validate_salary,
    validate_attendance
)

from storage import load_employees, save_employees


def display_menu():
    print("\n======= EMPLOYEE MANAGEMENT SYSTEM =======")
    print("1. Register employee")
    print("2. Calculate salary")
    print("3. Record attendance")
    print("4. View all employees")
    print("5. Search employee")
    print("6. Delete employee")
    print("7. Exit")


def register_employee_record(employees):
    name = input("Enter employee name: ").strip()
    department = input("Enter department: ").strip()
    employee_id = input("Enter employee ID: ").strip()

    if not validate_employee_name(name):
        print("Invalid employee name.")
        return

    if not validate_department(department):
        print("Invalid department.")
        return

    if not validate_employee_id(employee_id):
        print("Employee ID must be a positive number.")
        return

    employee_id = str(int(employee_id))

    employee = register_employee(name, department, employee_id)

    if add_employee(employees, employee):
        save_employees(employees)
        print("Employee registered successfully.")
    else:
        print("An employee with this ID already exists.")


def process_salary(employees):
    employee_id = input("Enter employee ID: ").strip()
    employee = search_employee(employees, employee_id)

    if employee is None:
        print("Employee not found.")
        return

    basic_salary = input("Enter basic salary: ")
    bonus = input("Enter bonus: ")

    if not validate_salary(basic_salary):
        print("Invalid basic salary.")
        return

    if not validate_salary(bonus):
        print("Invalid bonus.")
        return

    update_employee_salary(
        employee,
        float(basic_salary),
        float(bonus)
    )

    save_employees(employees)
    print("Salary updated successfully.")


def process_attendance(employees):
    employee_id = input("Enter employee ID: ").strip()
    employee = search_employee(employees, employee_id)

    if employee is None:
        print("Employee not found.")
        return

    status = input("Enter present or absent: ").strip()

    if not validate_attendance(status):
        print("Invalid attendance status.")
        return

    mark_attendance(employee, status)
    save_employees(employees)

    print("Attendance recorded successfully.")


def view_employees(employees):
    if not employees:
        print("No employee records available.")
        return

    for employee in employees.values():
        print("\n-------------------------")
        for key, value in employee.items():
            print(f"{key}: {value}")


def search_employee_record(employees):
    employee_id = input("Enter employee ID: ").strip()
    employee = search_employee(employees, employee_id)

    if employee is None:
        print("Employee not found.")
    else:
        for key, value in employee.items():
            print(f"{key}: {value}")


def remove_employee(employees):
    employee_id = input("Enter employee ID: ").strip()

    if delete_employee(employees, employee_id):
        save_employees(employees)
        print("Employee deleted successfully.")
    else:
        print("Employee not found.")


def manage_employee():
    employees = load_employees()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_employee_record(employees)

        elif choice == "2":
            process_salary(employees)

        elif choice == "3":
            process_attendance(employees)

        elif choice == "4":
            view_employees(employees)

        elif choice == "5":
            search_employee_record(employees)

        elif choice == "6":
            remove_employee(employees)

        elif choice == "7":
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    manage_employee()
