
def mark_attendance(employee, attendance_status):
    employee["attendance_status"] = attendance_status.lower().strip()

    return employee
