# Employee Payroll Management System

A Python-based Employee Payroll Management System using MySQL for data storage, Flask for REST API development, and ReportLab for PDF payslip generation.

The application supports employee management, attendance tracking, salary calculation, and payslip generation through a menu-driven interface. It also includes manual and automated software testing using Postman and Pytest.

## Features

### Employee Management (CRUD)

- Add new employees
- View all employees
- Search employees by ID
- Update employee details
- Delete employee records

### Attendance Management

- Record monthly employee attendance
- View attendance details
- Update attendance records
- Prevent duplicate monthly attendance records
- Calculate absent days automatically

### Payroll Management

- Calculate salary based on attendance
- Calculate HRA and DA allowances
- Calculate PF deductions
- Calculate gross and net salary
- Handle invalid attendance values

### Payslip Generation

- Display payslips in the terminal
- Generate formatted PDF payslips
- Organize generated payslips in a dedicated folder

### REST API

- Retrieve all employees
- Retrieve a specific employee by ID
- Create employee records
- Validate JSON requests
- Handle duplicate employee IDs
- Handle database connection and SQL errors
- Return appropriate HTTP status codes

### Software Testing

- Manual API testing
- Automated API testing
- Unit testing
- Database integration testing
- Positive and negative testing
- Boundary Value Analysis
- Equivalence Partitioning
- Data-driven testing
- Regression testing and retesting
- Mocking and Pytest fixtures
- Code coverage analysis
- Defect identification and resolution

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| MySQL | Database management |
| MySQL Connector | Database connectivity |
| Flask | REST API development |
| ReportLab | PDF payslip generation |
| Postman | Manual and automated API testing |
| Pytest | Automated testing |
| unittest.mock | Mocking dependencies |
| pytest-cov | Code coverage analysis |
| python-dotenv | Environment configuration |
| Git and GitHub | Version control |
| VS Code | Development environment |

## Project Structure

```text
Employee_Payroll_System/
│
├── main.py
├── api.py
├── employee.py
├── attendance.py
├── database.py
├── payroll.py
├── payslip.py
├── pdf_payslip.py
├── validation.py
├── requirements.txt
├── README.md
│
├── tests/
│   ├── test_api.py
│   ├── test_employee.py
│   ├── test_employee_validation.py
│   ├── test_validation.py
│   ├── test_payroll.py
│   └── test_integration.py
│
└── docs/
    └── Employee_Payroll_Test_Cases.xlsx
```

Generated payslips, environment variables, virtual environments, and testing cache files are excluded from version control.

## Database Setup

Install MySQL Server 8.0 or a compatible version.

Create the application database:

```sql
CREATE DATABASE employee_payroll;
USE employee_payroll;
```

### Employees Table

```sql
CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2)
);
```

### Attendance Table

```sql
CREATE TABLE attendance (
    attendance_id INT AUTO_INCREMENT PRIMARY KEY,
    emp_id INT NOT NULL,
    working_days INT NOT NULL,
    present_days INT NOT NULL,
    attendance_month DATE NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
    CONSTRAINT unique_employee_month
    UNIQUE (emp_id, attendance_month)
);
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/pitchukaveerababu/Employee-Payroll-System.git
```

### 2. Navigate to the project folder

```bash
cd Employee-Payroll-System/Employee_Payroll_System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file alongside `database.py`.

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=employee_payroll
DB_PORT=3306
```

Replace the placeholder password with your local MySQL password.

Never commit actual database credentials to GitHub. The `.env` file is excluded using `.gitignore`.

### 7. Run the console application

```bash
python main.py
```

### 8. Start the REST API

```bash
python api.py
```

Local API base URL:

```text
http://127.0.0.1:5000
```

The REST API is intended for local development and currently does not implement authentication.

## Application Menu

```text
===== EMPLOYEE PAYROLL SYSTEM =====

1. Add Employee
2. View Employees
3. Search for Employee
4. Update Employee
5. Delete Employee
6. Mark Attendance
7. View Attendance
8. Generate Payroll
9. Generate Payslip
10. Update Attendance
11. Exit
```

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Check API availability |
| GET | `/api/employees` | Retrieve all employees |
| GET | `/api/employees/{emp_id}` | Retrieve employee by ID |
| POST | `/api/employees` | Create a new employee |

### Example POST Request

Endpoint:

```text
POST /api/employees
```

Request body:

```json
{
    "emp_id": 105,
    "emp_name": "Test Employee",
    "department": "IT",
    "salary": 45000
}
```

### Example Successful Response

HTTP Status: `201 Created`

```json
{
    "status": "success",
    "message": "Employee created successfully",
    "data": {
        "emp_id": 105,
        "emp_name": "Test Employee",
        "department": "IT",
        "salary": "45000.00"
    }
}
```

### HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful retrieval |
| 201 | Employee created |
| 400 | Invalid input |
| 404 | Resource not found |
| 405 | Method not allowed |
| 409 | Duplicate employee ID |
| 500 | Internal server error |
| 503 | Database connection unavailable |

## Salary Calculation

The application uses the following simplified payroll rules:

- HRA = 20% of basic salary
- DA = 10% of basic salary
- PF = 12% of monthly basic salary
- Earned Basic = (Basic Salary / Working Days) × Present Days
- Earned HRA = (HRA / Working Days) × Present Days
- Earned DA = (DA / Working Days) × Present Days
- Gross Salary = Earned Basic + Earned HRA + Earned DA
- Net Salary = Maximum of zero and (Gross Salary - PF)

### Payroll Validation

- Working days must be greater than zero.
- Present days cannot be negative.
- Present days cannot exceed working days.
- Net salary cannot be negative under the project's demonstration policy.

**Note:** These are simplified educational payroll calculations and are not intended to represent statutory payroll rules.

## Software Testing

The project includes 51 automated Pytest test cases covering API functionality, input validation, salary calculations, exception handling, and database integration.

### Test Suite

| Test Module | Number of Test Cases |
|---|---:|
| Health Check API | 3 |
| Employee GET APIs | 10 |
| Employee POST API and Validation | 14 |
| Application Input Validation | 16 |
| Payroll Calculation | 7 |
| Database Integration | 1 |
| **Total** | **51** |

### Final Test Execution Results

| Metric | Result |
|---|---:|
| Total test cases | 51 |
| Passed | 51 |
| Failed | 0 |
| Pass Rate | 100% |
| Execution Time | 1.30 seconds |

Latest regression test output:

```text
========== 51 passed in 1.30s ============
```

The pass rate represents the latest test execution result, not the code coverage percentage.

### Postman Testing

Postman was used to perform:

- Manual API testing
- Positive and negative testing
- HTTP status code validation
- JSON response validation
- Employee field validation
- Duplicate employee testing
- Invalid input testing
- Automated regression testing using Collection Runner

The initial Postman regression collection contained six API requests and 20 assertions, which were reported as passing.

### Pytest Automation

Pytest was used to implement:

- Unit testing of individual functions
- Flask API testing using Flask Test Client
- Database mocking using MagicMock and patch
- Data-driven testing using pytest.mark.parametrize
- Exception testing using pytest.raises
- Console output validation using capsys
- Test fixtures for database integration
- Regression testing and retesting

### Testing Techniques

| Technique | Implementation |
|---|---|
| Unit Testing | Payroll calculations and input validation |
| Integration Testing | Flask API and MySQL database communication |
| Positive Testing | Valid employee creation and retrieval |
| Negative Testing | Invalid employee IDs, salaries, and requests |
| Boundary Value Analysis | Salary and input validation boundaries |
| Equivalence Partitioning | Valid and invalid input groups |
| Data-Driven Testing | Multiple inputs using parameterized tests |
| Regression Testing | Execution of the complete test suite |
| Retesting | Verification of previously identified defects |
| Mocking | Simulated database connections and SQL failures |

## Integration Testing Setup

A separate test database is used to prevent automated tests from modifying original employee records.

Create the test database:

```sql
CREATE DATABASE IF NOT EXISTS employee_payroll_test;

CREATE TABLE IF NOT EXISTS employee_payroll_test.employees
LIKE employee_payroll.employees;
```

The integration test performs actual employee creation and retrieval using the test database and includes fixture-based cleanup of temporary test records.

## Running Automated Tests

Execute the following commands from the project folder.

### Run all test cases

```bash
python -m pytest tests/ -v
```

### Run API tests

```bash
python -m pytest tests/test_api.py -v
```

### Run employee tests

```bash
python -m pytest tests/test_employee.py -v
```

### Run employee validation tests

```bash
python -m pytest tests/test_employee_validation.py -v
```

### Run input validation tests

```bash
python -m pytest tests/test_validation.py -v
```

### Run payroll tests

```bash
python -m pytest tests/test_payroll.py -v
```

### Run integration tests

```bash
python -m pytest tests/test_integration.py -v
```

### Generate code coverage report

```bash
python -m pytest tests/ -v --cov=api --cov=payroll --cov=validation --cov-report=term-missing
```

### Generate HTML coverage report

```bash
python -m pytest tests/ --cov=api --cov=payroll --cov=validation --cov-report=html
```

Open `htmlcov/index.html` to view the generated coverage report.

## Defect Identification and Resolution

During payroll testing, three defects were identified and addressed.

| Bug ID | Identified Defect | Implemented Fix |
|---|---|---|
| BUG-001 | Negative net salary with zero attendance | Prevent negative net salary |
| BUG-002 | Division by zero when working days are zero | Validate working days |
| BUG-003 | Present days greater than working days accepted | Validate attendance range |

The defects were identified through automated edge-case testing.

After implementing the fixes, retesting and regression testing were performed. All three payroll edge-case tests passed in the final 51-test execution.

## Testing Documentation

The project includes an Excel test case document containing:

- Test case IDs
- Test scenarios
- Test inputs
- Expected results
- Actual results
- Execution statuses
- Defect history
- Test execution summary

The workbook preserves the evidence available when it was prepared, including historical failures and results that were awaiting verification at that time.

The latest regression execution confirms that all 51 Pytest cases passed.

[View Test Case Document](docs/Employee_Payroll_Test_Cases.xlsx)

## Future Enhancements

- Authentication and role-based authorization
- Complete employee CRUD REST APIs
- Attendance and payroll REST APIs
- Salary history and payroll records
- Monthly payroll reports
- Automated email delivery of payslips
- Web-based dashboard
- Advanced security testing
- Performance testing

## Author

**Veera Babu**

GitHub: https://github.com/pitchukaveerababu

## Project Purpose

This project was developed for educational and portfolio purposes to demonstrate practical knowledge of:

- Python application development
- Object-oriented programming
- MySQL database management
- REST API development
- Software testing
- Test automation
- Defect identification and resolution
- Version control using Git and GitHub