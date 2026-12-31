import pytest
from unittest.mock import patch
from validation import (
    get_integer,
    get_positive_float,
    get_non_empty_string,
    get_non_negative_integer
)

def test_valid_integer():

    with patch("builtins.input", return_value="10"):
        result = get_integer("Enter a number: ")

    assert result == 10


def test_negative_integer():

    with patch("builtins.input", side_effect=["-5", "10"]):
        result = get_integer("Enter a number: ")

    assert result == 10


def test_invalid_integer():

    with patch("builtins.input", side_effect=["abc", "20"]):
        result = get_integer("Enter a number: ")

    assert result == 20

@pytest.mark.parametrize("inputs, expected", [
    (["45000.50"], 45000.50),
    (["-500", "100"], 100.0),
    (["0", "200"], 200.0),
    (["abc", "500"], 500.0)
])
def test_positive_float(inputs, expected):

    with patch("builtins.input", side_effect=inputs):
        result = get_positive_float("Enter salary: ")

    assert result == expected


@pytest.mark.parametrize("inputs, expected", [
    (["Veera"], "Veera"),
    (["", "Veera"], "Veera"),
    (["   ", "IT"], "IT"),
    (["  HR  "], "HR")
])
def test_non_empty_string(inputs, expected):

    with patch("builtins.input", side_effect=inputs):
        result = get_non_empty_string("Enter name: ")

    assert result == expected


@pytest.mark.parametrize("inputs, expected", [
    (["0"], 0),
    (["10"], 10),
    (["-5", "0"], 0),
    (["abc", "20"], 20)
])
def test_non_negative_integer(inputs, expected):

    with patch("builtins.input", side_effect=inputs):
        result = get_non_negative_integer("Enter number: ")

    assert result == expected


def test_integer_error_message(capsys):

    with patch("builtins.input", side_effect=["-5", "10"]):
        result = get_integer("Enter number: ")

    captured = capsys.readouterr()

    assert result == 10
    assert "Please enter a positive number!" in captured.out