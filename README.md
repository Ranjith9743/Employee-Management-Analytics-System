# Employee Management & Analytics System using Python

## Project Overview
A menu-driven mini project that demonstrates Python programming concepts through an employee management application.

## Features
- Add employee
- Update employee
- Delete employee
- Search employee
- Display employees
- SQLite CRUD database
- CSV and JSON export
- Logging
- Exception handling
- OOP
- Decorators
- Generator
- Context manager
- lambda, map(), filter(), reduce()
- functools
- Optional Pandas analytics
- Optional requests API demonstration
- Automated tests

## Requirements
Python 3.9+ recommended.

Install optional dependencies:

```bash
pip install pandas requests pytest
```

The core application works with Python's standard library even if Pandas/requests are unavailable.

## How to Run

```bash
python employee_management.py
```

The SQLite database is created automatically in `data/employees.db`.

The first run inserts four sample employees so that the analytics and search features can be demonstrated immediately.

## Run Tests

```bash
pytest -q
```

If pytest is not installed:

```bash
pip install pytest
```

## Generated Files
- `data/employees.db` - SQLite database
- `data/employee_data.json` - JSON export
- `reports/employee_report.csv` - CSV export
- `logs/employee_system.log` - application log

## Python Concepts Demonstrated

### OOP
`Employee` and `EmployeeManager` are classes. Employee data is represented as objects and converted to dictionaries for database operations.

### Decorators
`log_action` records function execution and `validate_employee` validates employee input before insertion.

### Context Manager
`get_connection()` manages SQLite connection creation, commit, rollback and closing.

### Generator
`employee_generator()` yields employee records one at a time.

### Functional Programming
- `lambda` is used for sorting and transformations.
- `map()` extracts salary values.
- `filter()` finds high earners.
- `reduce()` calculates total salary.
- `functools.wraps` preserves decorated function metadata.

### Database
SQLite provides persistent CRUD storage.

### Reliability
The application uses exception handling and logging. Pytest test cases cover CRUD and validation.

## Optional API
Menu option 9 uses JSONPlaceholder through the `requests` library. It is optional and requires internet access.

## Sample Explanation for Evaluation
This project is a command-line employee management system. SQLite is used as the persistent database because it supports CRUD operations without requiring a separate database server. OOP organizes the application, decorators provide logging and validation, a context manager safely handles database connections, generators provide efficient iteration, and map/filter/reduce demonstrate functional programming. CSV and JSON exports provide portable reports, while pytest verifies important operations.
