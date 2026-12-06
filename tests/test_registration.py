
import unittest

from employees.registration import (
    register_employee,
    add_employee,
    search_employee,
    delete_employee
)


class TestRegistration(unittest.TestCase):

    def setUp(self):
        self.employees = {}

    def test_register_employee(self):
        employee = register_employee("Abdul", "IT", 101)

        self.assertEqual(employee["employee_name"], "Abdul")
        self.assertEqual(employee["department"], "IT")

    def test_add_employee(self):
        employee = register_employee("Abdul", "IT", 101)

        result = add_employee(self.employees, employee)

        self.assertTrue(result)
        self.assertIn("101", self.employees)

    def test_duplicate_employee(self):
        first = register_employee("Abdul", "IT", 101)
        second = register_employee("Sufi", "HR", 101)

        add_employee(self.employees, first)
        result = add_employee(self.employees, second)

        self.assertFalse(result)

    def test_search_employee(self):
        employee = register_employee("Abdul", "IT", 101)
        add_employee(self.employees, employee)

        result = search_employee(self.employees, 101)

        self.assertEqual(result["employee_name"], "Abdul")

    def test_delete_employee(self):
        employee = register_employee("Abdul", "IT", 101)
        add_employee(self.employees, employee)

        result = delete_employee(self.employees, 101)

        self.assertTrue(result)
        self.assertNotIn("101", self.employees)


if __name__ == "__main__":
    unittest.main()
