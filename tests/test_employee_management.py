import sqlite3
import tempfile
import unittest
from pathlib import Path

import employee_management as app


class EmployeeManagementTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.original_db = app.DB_PATH
        cls.temp_dir = Path(tempfile.mkdtemp())
        app.DB_PATH = cls.temp_dir / "test_employees.db"

    @classmethod
    def tearDownClass(cls):
        app.DB_PATH = cls.original_db

    def setUp(self):
        if app.DB_PATH.exists():
            app.DB_PATH.unlink()
        self.manager = app.EmployeeManager()

    def sample(self, employee_id="T001"):
        return {
            "employee_id": employee_id,
            "name": "Test User",
            "age": 25,
            "department": "IT",
            "designation": "Developer",
            "salary": 60000,
            "email": "test@example.com",
            "phone": "9999999999",
            "joining_date": "2026-08-17"
        }

    def test_add_and_get_employee(self):
        self.manager.add_employee(self.sample())
        employee = self.manager.get_employee("T001")
        self.assertIsNotNone(employee)
        self.assertEqual(employee["name"], "Test User")

    def test_update_employee(self):
        self.manager.add_employee(self.sample())
        self.manager.update_employee("T001", {"salary": 75000, "department": "Cloud"})
        employee = self.manager.get_employee("T001")
        self.assertEqual(employee["salary"], 75000)
        self.assertEqual(employee["department"], "Cloud")

    def test_search_employee(self):
        self.manager.add_employee(self.sample())
        results = self.manager.search("developer")
        self.assertEqual(len(results), 1)

    def test_delete_employee(self):
        self.manager.add_employee(self.sample())
        self.manager.delete_employee("T001")
        self.assertIsNone(self.manager.get_employee("T001"))

    def test_invalid_employee(self):
        invalid = self.sample()
        invalid["age"] = 16
        with self.assertRaises(ValueError):
            self.manager.add_employee(invalid)


if __name__ == "__main__":
    unittest.main()
