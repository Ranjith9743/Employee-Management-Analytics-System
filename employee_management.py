import csv
import json
import logging
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from functools import reduce, wraps
from pathlib import Path

try:
    import pandas as pd
except ImportError:
    pd = None

try:
    import requests
except ImportError:
    requests = None


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"
DB_PATH = DATA_DIR / "employees.db"
JSON_PATH = DATA_DIR / "employee_data.json"
CSV_PATH = REPORTS_DIR / "employee_report.csv"
LOG_PATH = LOGS_DIR / "employee_system.log"

for directory in (DATA_DIR, REPORTS_DIR, LOGS_DIR):
    directory.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)


def log_action(func):
    """Decorator that logs successful and failed function calls."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("Started: %s", func.__name__)
        try:
            result = func(*args, **kwargs)
            logger.info("Completed: %s", func.__name__)
            return result
        except Exception as exc:
            logger.exception("Failed: %s | %s", func.__name__, exc)
            raise
    return wrapper


def validate_employee(func):
    """Decorator for basic employee input validation."""
    @wraps(func)
    def wrapper(self, employee):
        if not isinstance(employee, dict):
            raise ValueError("Employee data must be a dictionary.")

        required = ["employee_id", "name", "age", "department",
                    "designation", "salary", "email", "phone", "joining_date"]

        missing = [field for field in required if not str(employee.get(field, "")).strip()]
        if missing:
            raise ValueError("Missing fields: " + ", ".join(missing))

        if int(employee["age"]) < 18:
            raise ValueError("Employee age must be 18 or above.")

        if float(employee["salary"]) < 0:
            raise ValueError("Salary cannot be negative.")

        return func(self, employee)
    return wrapper


@contextmanager
def get_connection():
    """Context manager for SQLite connection handling."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


class Employee:
    """Represents an employee record."""

    def __init__(self, employee_id, name, age, department, designation,
                 salary, email, phone, joining_date):
        self.employee_id = str(employee_id).strip()
        self.name = str(name).strip().title()
        self.age = int(age)
        self.department = str(department).strip()
        self.designation = str(designation).strip()
        self.salary = float(salary)
        self.email = str(email).strip().lower()
        self.phone = str(phone).strip()
        self.joining_date = str(joining_date).strip()

    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "age": self.age,
            "department": self.department,
            "designation": self.designation,
            "salary": self.salary,
            "email": self.email,
            "phone": self.phone,
            "joining_date": self.joining_date,
        }

    def __str__(self):
        return (
            f"{self.employee_id:<10} {self.name:<20} {self.age:<5} "
            f"{self.department:<15} {self.designation:<20} "
            f"₹{self.salary:,.2f}"
        )


class EmployeeManager:
    """Handles SQLite CRUD operations and employee analytics."""

    def __init__(self):
        self.create_table()

    @log_action
    def create_table(self):
        with get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    employee_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    department TEXT NOT NULL,
                    designation TEXT NOT NULL,
                    salary REAL NOT NULL,
                    email TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    joining_date TEXT NOT NULL
                )
            """)

    @validate_employee
    @log_action
    def add_employee(self, employee):
        query = """
            INSERT INTO employees
            (employee_id, name, age, department, designation, salary, email, phone, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        with get_connection() as conn:
            conn.execute(query, tuple(employee[field] for field in [
                "employee_id", "name", "age", "department", "designation",
                "salary", "email", "phone", "joining_date"
            ]))

    @log_action
    def update_employee(self, employee_id, updates):
        allowed = {
            "name", "age", "department", "designation",
            "salary", "email", "phone", "joining_date"
        }
        clean_updates = {k: v for k, v in updates.items() if k in allowed and str(v).strip()}

        if not clean_updates:
            raise ValueError("No valid fields were supplied for update.")

        if "name" in clean_updates:
            clean_updates["name"] = str(clean_updates["name"]).strip().title()
        if "department" in clean_updates:
            clean_updates["department"] = str(clean_updates["department"]).strip().title()
        if "designation" in clean_updates:
            clean_updates["designation"] = str(clean_updates["designation"]).strip().title()
        if "email" in clean_updates:
            clean_updates["email"] = str(clean_updates["email"]).strip().lower()
        if "age" in clean_updates:
            clean_updates["age"] = int(clean_updates["age"])
            if clean_updates["age"] < 18:
                raise ValueError("Age must be 18 or above.")
        if "salary" in clean_updates:
            clean_updates["salary"] = float(clean_updates["salary"])
            if clean_updates["salary"] < 0:
                raise ValueError("Salary cannot be negative.")

        set_clause = ", ".join(f"{key} = ?" for key in clean_updates)
        values = list(clean_updates.values()) + [employee_id]

        with get_connection() as conn:
            cursor = conn.execute(
                f"UPDATE employees SET {set_clause} WHERE employee_id = ?",
                values
            )
            if cursor.rowcount == 0:
                raise LookupError("Employee not found.")

    @log_action
    def delete_employee(self, employee_id):
        with get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM employees WHERE employee_id = ?",
                (employee_id,)
            )
            if cursor.rowcount == 0:
                raise LookupError("Employee not found.")

    @log_action
    def get_employee(self, employee_id):
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM employees WHERE employee_id = ?",
                (employee_id,)
            ).fetchone()
            return dict(row) if row else None

    @log_action
    def get_all_employees(self):
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM employees ORDER BY employee_id"
            ).fetchall()
            return [dict(row) for row in rows]

    def search(self, keyword):
        """Search using string manipulation across common fields."""
        keyword = str(keyword).strip().lower()
        employees = self.get_all_employees()
        return [
            employee for employee in employees
            if keyword in employee["employee_id"].lower()
            or keyword in employee["name"].lower()
            or keyword in employee["department"].lower()
            or keyword in employee["designation"].lower()
            or keyword in employee["email"].lower()
        ]

    def employee_generator(self, employees=None):
        """Generator/iterator for memory-efficient employee traversal."""
        employees = self.get_all_employees() if employees is None else employees
        for employee in employees:
            yield employee

    def analytics(self):
        employees = self.get_all_employees()
        if not employees:
            return None

        salaries = list(map(lambda emp: float(emp["salary"]), employees))
        high_earners = list(filter(lambda emp: float(emp["salary"]) >= 100000, employees))
        total_salary = reduce(lambda a, b: a + b, salaries, 0)

        departments = {}
        for employee in employees:
            departments[employee["department"]] = departments.get(employee["department"], 0) + 1

        sorted_by_salary = sorted(employees, key=lambda emp: float(emp["salary"]), reverse=True)

        return {
            "total_employees": len(employees),
            "average_salary": total_salary / len(salaries),
            "highest_salary": max(salaries),
            "lowest_salary": min(salaries),
            "high_earners": high_earners,
            "departments": departments,
            "top_earners": sorted_by_salary[:3],
        }

    @log_action
    def export_csv(self):
        employees = self.get_all_employees()
        fields = [
            "employee_id", "name", "age", "department", "designation",
            "salary", "email", "phone", "joining_date"
        ]
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(employees)
        return CSV_PATH

    @log_action
    def export_json(self):
        employees = self.get_all_employees()
        with open(JSON_PATH, "w", encoding="utf-8") as file:
            json.dump(employees, file, indent=4)
        return JSON_PATH

    def pandas_report(self):
        """Optional Pandas-based reporting."""
        if pd is None:
            return None

        employees = self.get_all_employees()
        if not employees:
            return None

        df = pd.DataFrame(employees)
        report = {
            "total_employees": int(len(df)),
            "average_salary": float(df["salary"].mean()),
            "department_summary": df.groupby("department")["salary"].agg(
                ["count", "mean", "max"]
            ).round(2).to_dict("index")
        }
        return report

    def public_api_demo(self):
        """Optional requests demo using a public API."""
        if requests is None:
            return "requests is not installed."

        try:
            response = requests.get(
                "https://jsonplaceholder.typicode.com/todos/1",
                timeout=5
            )
            response.raise_for_status()
            data = response.json()
            return f"API demo successful: {data.get('title')}"
        except requests.RequestException as exc:
            return f"API demo unavailable: {exc}"


def display_employee(employee):
    if not employee:    
        print("No employee found.")
        return

    print("\nEmployee Details")
    print("-" * 50)
    for key, value in employee.items():
        if key == "salary":
            value = f"₹{float(value):,.2f}"
        print(f"{key.replace('_', ' ').title():15}: {value}")


def display_employees(employees):
    if not employees:
        print("No employees found.")
        return

    print("\n" + "=" * 105)
    print(f"{'ID':<10} {'Name':<20} {'Age':<5} {'Department':<15} "
          f"{'Designation':<20} {'Salary':>15}")
    print("=" * 105)

    for employee in employees:
        print(
            f"{employee['employee_id']:<10} "
            f"{employee['name']:<20} "
            f"{employee['age']:<5} "
            f"{employee['department']:<15} "
            f"{employee['designation']:<20} "
            f"₹{float(employee['salary']):>14,.2f}"
        )
    print("=" * 105)


def input_employee():
    return {
        "employee_id": input("Employee ID: ").strip(),
        "name": input("Name: ").strip(),
        "age": input("Age: ").strip(),
        "department": input("Department: ").strip(),
        "designation": input("Designation: ").strip(),
        "salary": input("Salary: ").strip(),
        "email": input("Email: ").strip(),
        "phone": input("Phone: ").strip(),
        "joining_date": input("Joining Date (YYYY-MM-DD): ").strip(),
    }


def seed_sample_data(manager):
    """Adds sample employees only when the database is empty."""
    if manager.get_all_employees():
        return

    samples = [
        Employee("E001", "Ravi Kumar", 24, "IT", "Python Developer",
                 65000, "ravi@example.com", "9876543210", "2026-01-15"),
        Employee("E002", "Anita Sharma", 26, "HR", "HR Executive",
                 55000, "anita@example.com", "9876543211", "2026-02-10"),
        Employee("E003", "Kiran Rao", 28, "Finance", "Financial Analyst",
                 85000, "kiran@example.com", "9876543212", "2025-11-20"),
        Employee("E004", "Meena Patel", 30, "IT", "Cloud Engineer",
                 120000, "meena@example.com", "9876543213", "2025-09-01"),
    ]

    for employee in samples:
        try:
            manager.add_employee(employee.to_dict())
        except sqlite3.IntegrityError:
            pass


def show_analytics(manager):
    result = manager.analytics()
    if not result:
        print("No data available for analytics.")
        return

    print("\n========== EMPLOYEE ANALYTICS ==========")
    print(f"Total employees : {result['total_employees']}")
    print(f"Average salary  : ₹{result['average_salary']:,.2f}")
    print(f"Highest salary  : ₹{result['highest_salary']:,.2f}")
    print(f"Lowest salary   : ₹{result['lowest_salary']:,.2f}")

    print("\nDepartment counts:")
    for department, count in result["departments"].items():
        print(f"  {department}: {count}")

    print("\nHigh earners (salary >= ₹100,000):")
    display_employees(result["high_earners"])

    print("\nTop 3 earners:")
    display_employees(result["top_earners"])

    pandas_result = manager.pandas_report()
    if pandas_result:
        print("\nPandas report generated successfully.")
        print("Pandas department summary:")
        for department, values in pandas_result["department_summary"].items():
            print(f"  {department}: {values}")


def main():
    manager = EmployeeManager()
    seed_sample_data(manager)

    while True:
        print("""
=========================================
   EMPLOYEE MANAGEMENT & ANALYTICS
=========================================
1. Add Employee
2. Update Employee
3. Delete Employee
4. Search Employee
5. Display All Employees
6. Employee Analytics
7. Export CSV
8. Export JSON
9. API Demo
10. Exit
=========================================
""")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                employee = input_employee()
                manager.add_employee(employee)
                print("Employee added successfully.")

            elif choice == "2":
                employee_id = input("Enter Employee ID: ").strip()
                print("Leave a field blank to keep its current value.")
                updates = {}
                fields = ["name", "age", "department", "designation",
                          "salary", "email", "phone", "joining_date"]
                for field in fields:
                    value = input(f"{field.replace('_', ' ').title()}: ").strip()
                    if value:
                        updates[field] = value
                manager.update_employee(employee_id, updates)
                print("Employee updated successfully.")

            elif choice == "3":
                employee_id = input("Enter Employee ID: ").strip()
                manager.delete_employee(employee_id)
                print("Employee deleted successfully.")

            elif choice == "4":
                keyword = input("Enter ID, name, department, designation or email: ")
                display_employees(manager.search(keyword))

            elif choice == "5":
                display_employees(manager.get_all_employees())

            elif choice == "6":
                show_analytics(manager)

            elif choice == "7":
                path = manager.export_csv()
                print(f"CSV exported to: {path}")

            elif choice == "8":
                path = manager.export_json()
                print(f"JSON exported to: {path}")

            elif choice == "9":
                print(manager.public_api_demo())

            elif choice == "10":
                print("Thank you for using Employee Management System.")
                break

            else:
                print("Invalid choice. Please select 1-10.")

        except (ValueError, LookupError, sqlite3.Error) as exc:
            print(f"Operation failed: {exc}")
            logger.warning("User operation failed: %s", exc)
        except Exception as exc:
            print(f"Unexpected error: {exc}")
            logger.exception("Unexpected application error: %s", exc)


if __name__ == "__main__":
    main()
