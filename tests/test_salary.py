
import unittest

from employees.salary import calculate_salary, update_employee_salary


class TestSalary(unittest.TestCase):

    def test_calculate_salary(self):
        result = calculate_salary(50000, 10000)
        self.assertEqual(result, 60000)

    def test_update_employee_salary(self):
        employee = {"employee_name": "Abdul", "salary": 0}

        update_employee_salary(employee, 50000, 10000)

        self.assertEqual(employee["salary"], 60000)


if __name__ == "__main__":
    unittest.main()
