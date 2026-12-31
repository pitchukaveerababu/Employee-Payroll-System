from api import app
from unittest.mock import patch, MagicMock
import mysql.connector

def test_get_all_employees():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchall.return_value = [
        {
            "emp_id": 101,
            "emp_name": "Ravi",
            "department": "IT",
            "salary": "35000.00"
        }
    ]

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()
        response = client.get("/api/employees")

        assert response.status_code == 200
        assert response.json["status"] == "success"
        assert response.json["count"] == 1
        assert response.json["data"][0]["emp_name"] == "Ravi"
def test_empty_employees():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.fetchall.return_value = []

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()
        response = client.get("/api/employees")

        assert response.status_code == 200
        assert response.json["status"] == "success"
        assert response.json["count"] == 0
        assert response.json["data"] == []

def test_database_connection_failure():

    with patch("api.connect_db", return_value=None):

        client = app.test_client()
        response = client.get("/api/employees")

        assert response.status_code == 503
        assert response.json["status"] == "error"
        assert response.json["message"] == "Database connection failed"

def test_sql_execution_failure():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.execute.side_effect = mysql.connector.Error(
        "SQL execution failed"
    )

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()
        response = client.get("/api/employees")

        assert response.status_code == 500
        assert response.json["status"] == "error"
        assert response.json["message"] == "Unable to retrieve employees"

        mock_cursor.close.assert_called_once()
        mock_connection.close.assert_called_once()


def test_get_employee_by_id():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchone.return_value = {
        "emp_id": 101,
        "emp_name": "Aryan",
        "department": "IT",
        "salary": "50000.00"
    }

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()
        response = client.get("/api/employees/101")

        assert response.status_code == 200
        assert response.json["status"] == "success"
        assert response.json["data"]["emp_id"] == 101
        assert response.json["data"]["emp_name"] == "Aryan"

        mock_cursor.close.assert_called_once()
        mock_connection.close.assert_called_once()


def test_employee_not_found():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.fetchone.return_value = None

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()
        response = client.get("/api/employees/999999")

        assert response.status_code == 404
        assert response.json["status"] == "error"
        assert response.json["message"] == "Employee not found"

def test_invalid_employee_id():

    client = app.test_client()
    response = client.get("/api/employees/abc")

    assert response.status_code == 404

def test_invalid_employee_method():

    client = app.test_client()
    response = client.post("/api/employees/101")

    assert response.status_code == 405

def test_get_employee_by_id_connection_failure():

    with patch("api.connect_db", return_value=None):

        client = app.test_client()
        response = client.get("/api/employees/101")

        assert response.status_code == 503
        assert response.json["status"] == "error"
        assert response.json["message"] == "Database connection failed"

def test_get_employee_by_id_sql_failure():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.execute.side_effect = mysql.connector.Error(
        "SQL execution failed"
    )

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()
        response = client.get("/api/employees/101")

        assert response.status_code == 500
        assert response.json["status"] == "error"
        assert response.json["message"] == "Unable to retrieve employee"

        mock_cursor.close.assert_called_once()
        mock_connection.close.assert_called_once()