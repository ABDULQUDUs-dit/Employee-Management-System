
from .registration import (
    register_employee,
    add_employee,
    search_employee,
    delete_employee
)

from .salary import (
    calculate_salary,
    update_employee_salary
)

from .attendance import mark_attendance

from .validation import (
    validate_employee_name,
    validate_department,
    validate_employee_id,
    validate_salary,
    validate_attendance
)
