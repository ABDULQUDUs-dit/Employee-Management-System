
import unittest

from employees.validation import (
    validate_employee_name,
    validate_department,
    validate_employee_id,
    validate_salary,
    validate_attendance
)


class TestValidation(unittest.TestCase):

    def test_employee_name(self):
        self.assertTrue(validate_employee_name("Abdul"))
        self.assertFalse(validate_employee_name(" "))

    def test_department(self):
        self.assertTrue(validate_department("IT"))
        self.assertFalse(validate_department(""))

    def test_employee_id(self):
        self.assertTrue(validate_employee_id("101"))
        self.assertFalse(validate_employee_id("-5"))
        self.assertFalse(validate_employee_id("abc"))

    def test_salary(self):
        self.assertTrue(validate_salary("50000"))
        self.assertFalse(validate_salary("-100"))

    def test_attendance(self):
        self.assertTrue(validate_attendance("present"))
        self.assertTrue(validate_attendance("ABSENT"))
        self.assertFalse(validate_attendance("unknown"))


if __name__ == "__main__":
    unittest.main()
