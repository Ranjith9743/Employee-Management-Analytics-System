# 💼 Employee Management & Analytics System

A Python-based **Employee Management & Analytics System** built as a mini project to demonstrate practical Python programming, database management, analytics, API integration, logging, and automated testing.

The application provides complete employee CRUD operations using **SQLite** and includes advanced Python concepts such as decorators, generators, context managers, functional programming, Pandas analytics, and pytest testing.

---

## 🚀 Features

### 👨‍💼 Employee Management

* ➕ Add employee
* 🔍 Search employee
* ✏️ Update employee
* 🗑️ Delete employee
* 📋 Display employee details
* 💾 Persistent SQLite database storage

### 📊 Employee Analytics

The system provides:

* Total employee count
* Average salary
* Highest salary
* Lowest salary
* Department-wise employee count
* High-earner identification
* Top 3 highest-paid employees
* Pandas-based department analysis

### 📁 Data Export

Employee records can be exported to:

* CSV
* JSON

### 🔐 Reliability & Monitoring

* Exception handling
* Application logging
* Input validation
* SQLite transaction handling
* Automated pytest testing

### 🌐 API Integration

The project includes an optional `requests` integration with a public REST API to demonstrate API consumption and JSON response handling.

---

## 🛠️ Technologies Used

| Technology   | Purpose                |
| ------------ | ---------------------- |
| Python       | Core application       |
| SQLite       | Employee database      |
| Pandas       | Data analysis          |
| Requests     | REST API integration   |
| Pytest       | Automated testing      |
| CSV          | Data export            |
| JSON         | Data exchange          |
| Logging      | Application monitoring |
| Git & GitHub | Version control        |

---

## 🧠 Python Concepts Demonstrated

This project intentionally demonstrates concepts covered during Python training.

### Object-Oriented Programming

The application uses classes such as:

* `Employee`
* `EmployeeManager`

### Functions

Functions are used for:

* Input handling
* Employee display
* Analytics
* Database operations
* Export operations

### Decorators

Two custom decorators are implemented:

* `log_action` — records function execution
* `validate_employee` — validates employee information

### Generators

A generator is used to iterate through employee records efficiently without creating unnecessary intermediate collections.

### Context Managers

A custom context manager safely manages SQLite connections, including:

* Connection creation
* Commit
* Rollback
* Connection closing

### Functional Programming

The project demonstrates:

```python
lambda
map()
filter()
reduce()
```

Examples include salary calculations, high-earner filtering, and employee sorting.

### Exception Handling

The application handles:

* Invalid user input
* Database errors
* Missing employees
* Invalid salary/age values
* API request errors
* Unexpected application errors

---

## 🗄️ Database

SQLite is used as the application's persistent database.

### Employee fields

```text
Employee ID
Name
Age
Department
Designation
Salary
Email
Phone
Joining Date
```

The database is automatically created when the application starts.

---

## 📂 Project Structure

```text
Employee-Management-Analytics-System/
│
├── employee_management.py
├── README.md
├── requirements.txt
├── run_project.bat
├── run_project.sh
│
├── data/
│   ├── employees.db
│   └── employee_data.json
│
├── reports/
│   └── employee_report.csv
│
├── logs/
│   └── employee_system.log
│
└── tests/
    └── test_employee_management.py
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ranjith9743/Employee-Management-Analytics-System.git
```

### 2. Navigate to the project

```bash
cd Employee-Management-Analytics-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The main application uses Python's standard library. Pandas, Requests and Pytest are included for analytics, API integration and testing.

---

## ▶️ Run the Application

Run:

```bash
python employee_management.py
```

On Windows, you can also use:

```text
run_project.bat
```

The application provides a menu-driven interface:

```text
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
```

---

## 📊 Sample Analytics

The application calculates:

```text
Total employees : 5
Average salary  : ₹79,000.00
Highest salary  : ₹120,000.00
Lowest salary   : ₹55,000.00
```

It also provides department-wise employee counts and identifies high earners.

---

## 📤 Exporting Data

### CSV

Employee records can be exported to:

```text
reports/employee_report.csv
```

### JSON

Employee records can be exported to:

```text
data/employee_data.json
```

---

## 🧪 Testing

The project includes automated tests using **pytest**.

Run:

```bash
python -m pytest -q
```

### Test coverage includes

* Employee creation
* Employee retrieval
* Employee update
* Employee search
* Employee deletion
* Invalid employee validation

### Test Result

```text
..... [100%]

5 passed
```

All five implemented tests passed successfully during project validation.

---

## 📝 Logging

Application activity is recorded in:

```text
logs/employee_system.log
```

Logging is used to track successful operations and exceptions, helping with debugging and reliability.

---

## 🌐 REST API Demonstration

The project includes an optional API demonstration using the Python `requests` library.

The application consumes a public REST API and processes the returned JSON response.

Example successful output:

```text
API demo successful: delectus aut autem
```

---

## 🎯 Learning Objectives

This project was developed to apply Python concepts in a practical application rather than using isolated examples.

It demonstrates how:

```text
Python
   ↓
OOP
   ↓
Database
   ↓
File Handling
   ↓
Analytics
   ↓
API Integration
   ↓
Logging
   ↓
Testing
```

can be combined to build a complete working application.

---

## 🔮 Future Enhancements

Possible future improvements include:

* Web-based user interface
* Role-based authentication
* Employee attendance management
* Salary prediction
* Advanced dashboards
* Cloud database integration
* Docker containerization
* CI/CD pipeline
* Cloud deployment
* Authentication and authorization
* Advanced security scanning

---

## 👨‍💻 Author

### Ranjith K

**Computer Science and Engineering Graduate — 2026**

Interested in:

`Cloud Computing` · `DevOps` · `DevSecOps` · `Python` · `AWS` · `Automation`

GitHub:
https://github.com/Ranjith9743

---

⭐ If you find this project useful, feel free to explore the repository and its implementation.
