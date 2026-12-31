import pytest
from api import app
from unittest.mock import patch,MagicMock


@pytest.mark.parametrize("field, value", [
    ("emp_id", -1),
    ("emp_id", 0),
    ("emp_id", "abc"),
    ("emp_name", ""),
    ("emp_name", " "),
    ("emp_name", "A" * 101),
    ("department", ""),
    ("department", "A" * 51),
    ("salary", -5000),
    ("salary", 0),
    ("salary", "abc"),
    ("salary", 100000000),
    ("salary", 45000.123)
])
def test_invalid_employee_data(field, value):

    data = {
        "emp_id": 9002,
        "emp_name": "Test Employee",
        "department": "QA",
        "salary": 45000
    }

    data[field] = value

    with patch("api.connect_db") as mock_db:

        client = app.test_client()

        response = client.post(
            "/api/employees",
            json=data
        )

        assert response.status_code == 400
        assert response.json["status"] == "error"

        mock_db.assert_not_called()

def test_create_employee_success():

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    data = {
        "emp_id": 9003,
        "emp_name": "Test Employee",
        "department": "QA",
        "salary": 45000
    }

    with patch("api.connect_db", return_value=mock_connection):

        client = app.test_client()

        response = client.post(
            "/api/employees",
            json=data
        )

        assert response.status_code == 201
        assert response.json["status"] == "success"
        assert response.json["data"]["emp_id"] == 9003

        mock_cursor.execute.assert_called_once()
        mock_connection.commit.assert_called_once()
        mock_connection.rollback.assert_not_called()
        mock_cursor.close.assert_called_once()
        mock_connection.close.assert_called_once()