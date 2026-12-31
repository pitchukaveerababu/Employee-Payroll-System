from flask import Flask, jsonify, request
from decimal import Decimal, InvalidOperation
from database import connect_db
import mysql.connector

app = Flask(__name__)


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "success",
        "message": "Employee Payroll API is running"
    }), 200


@app.route("/api/employees", methods=["GET"])
def get_employees():

    connection = connect_db()

    if connection is None:
        return jsonify({
            "status": "error",
            "message": "Database connection failed"
        }), 503

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT emp_id, emp_name, department, salary
            FROM employees
            ORDER BY emp_id
        """)

        employees = cursor.fetchall()

        return jsonify({
            "status": "success",
            "count": len(employees),
            "data": employees
        }), 200

    except mysql.connector.Error:
        return jsonify({
            "status": "error",
            "message": "Unable to retrieve employees"
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

@app.route("/api/employees/<int:emp_id>", methods=["GET"])
def get_employee_by_id(emp_id):

    connection = connect_db()

    if connection is None:
        return jsonify({
            "status": "error",
            "message": "Database connection failed"
        }), 503

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT emp_id, emp_name, department, salary
            FROM employees
            WHERE emp_id = %s
        """, (emp_id,))

        employee = cursor.fetchone()

        if employee is None:
            return jsonify({
                "status": "error",
                "message": "Employee not found"
            }), 404

        return jsonify({
            "status": "success",
            "data": employee
        }), 200

    except mysql.connector.Error:
        return jsonify({
            "status": "error",
            "message": "Unable to retrieve employee"
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

@app.route("/api/employees", methods=["POST"])
def create_employee():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Valid JSON body is required"
        }), 400

    emp_id = data.get("emp_id")
    emp_name = data.get("emp_name")
    department = data.get("department")
    salary = data.get("salary")

    # Validate employee ID
    if type(emp_id) is not int or not 1 <= emp_id <= 2147483647:
        return jsonify({
            "status": "error",
            "message": "Employee ID must be a valid positive integer"
        }), 400

    # Validate employee name
    if (
        not isinstance(emp_name, str)
        or not emp_name.strip()
        or len(emp_name.strip()) > 100
    ):
        return jsonify({
            "status": "error",
            "message": "Employee name must contain 1 to 100 characters"
        }), 400

    # Validate department
    if (
        not isinstance(department, str)
        or not department.strip()
        or len(department.strip()) > 50
    ):
        return jsonify({
            "status": "error",
            "message": "Department must contain 1 to 50 characters"
        }), 400

    # Validate salary
    try:
        salary = Decimal(str(salary))

        if (
            not salary.is_finite()
            or salary <= 0
            or salary > Decimal("99999999.99")
            or salary.as_tuple().exponent < -2
        ):
            raise ValueError

    except (InvalidOperation, ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Salary must be a valid positive amount with up to 2 decimal places"
        }), 400

    connection = connect_db()

    if connection is None:
        return jsonify({
            "status": "error",
            "message": "Database connection failed"
        }), 503

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO employees
            (emp_id, emp_name, department, salary)
            VALUES (%s, %s, %s, %s)
        """, (
            emp_id,
            emp_name.strip(),
            department.strip(),
            salary
        ))

        connection.commit()

        return jsonify({
            "status": "success",
            "message": "Employee created successfully",
            "data": {
                "emp_id": emp_id,
                "emp_name": emp_name.strip(),
                "department": department.strip(),
                "salary": format(salary, ".2f")
            }
        }), 201

    except mysql.connector.Error as err:

        connection.rollback()

        if err.errno == 1062:
            return jsonify({
                "status": "error",
                "message": "Employee ID already exists"
            }), 409

        return jsonify({
            "status": "error",
            "message": "Unable to create employee"
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    app.run(debug=True)
