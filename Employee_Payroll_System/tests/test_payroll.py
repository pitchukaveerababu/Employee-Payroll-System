import pytest
from types import SimpleNamespace
from payroll import calculate_salary


@pytest.mark.parametrize("present_days, expected_net", [
    (30, 35400),
    (20, 22400),
    (15, 15900)
])
def test_salary_calculation(present_days, expected_net):

    emp = SimpleNamespace(salary=30000)

    attendance = {
        "Working_days": 30,
        "Present_days": present_days
    }

    result = calculate_salary(emp, attendance)

    assert result["net"] == expected_net


def test_salary_components():

    emp = SimpleNamespace(salary=30000)

    attendance = {
        "Working_days": 30,
        "Present_days": 20
    }

    result = calculate_salary(emp, attendance)

    assert result["basic"] == 20000
    assert result["hra"] == 4000
    assert result["da"] == 2000
    assert result["gross"] == 26000
    assert result["pf"] == 3600
    assert result["net"] == 22400

def test_zero_attendance():

    emp = SimpleNamespace(salary=30000)

    attendance = {
        "Working_days": 30,
        "Present_days": 0
    }

    result = calculate_salary(emp, attendance)

    assert result["net"] >= 0


def test_zero_working_days():

    emp = SimpleNamespace(salary=30000)

    attendance = {
        "Working_days": 0,
        "Present_days": 0
    }

    with pytest.raises(ValueError):
        calculate_salary(emp, attendance)


def test_excess_attendance():

    emp = SimpleNamespace(salary=30000)

    attendance = {
        "Working_days": 30,
        "Present_days": 31
    }

    with pytest.raises(ValueError):
        calculate_salary(emp, attendance)