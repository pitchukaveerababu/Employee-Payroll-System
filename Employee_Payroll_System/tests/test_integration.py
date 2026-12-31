import os
import pytest
import mysql.connector
from unittest.mock import patch
from api import app


def connect_test_db():

    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database="employee_payroll_test",
        port=int(os.getenv("DB_PORT", "3306"))
    )


@pytest.fixture
def test_client():

    connection = connect_test_db()
    cursor = connection.cursor()

    cursor.execute("SELECT DATABASE()")

    assert cursor.fetchone()[0] == "employee_payroll_test"

    cursor.execute(
        "DELETE FROM employees WHERE emp_id = %s",
        (99001,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    try:
        with patch("api.connect_db", side_effect=connect_test_db):
            yield app.test_client()

    finally:
        connection = connect_test_db()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM employees WHERE emp_id = %s",
            (99001,)
        )

        connection.commit()
        cursor.close()
        connection.close()


def test_create_and_retrieve_employee(test_client):

    data = {
        "emp_id": 99001,
        "emp_name": "Integration Test Employee",
        "department": "QA",
        "salary": 45000
    }

    # Create employee in actual test database
    response = test_client.post(
        "/api/employees",
        json=data
    )

    assert response.status_code == 201

    # Retrieve employee from actual test database
    response = test_client.get(
        "/api/employees/99001"
    )

    assert response.status_code == 200
    assert response.json["data"]["emp_id"] == 99001
    assert response.json["data"]["emp_name"] == data["emp_name"]
    assert response.json["data"]["department"] == "QA"
    assert response.json["data"]["salary"] == "45000.00"