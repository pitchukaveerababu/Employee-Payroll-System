def calculate_salary(emp, attendance):

    basic_salary = emp.salary

    working_days = attendance["Working_days"]
    present_days = attendance["Present_days"]

    # BUG_002: Validate working days
    if working_days <= 0:
        raise ValueError("Working days must be greater than zero")

    # BUG_003: Validate present days
    if present_days < 0 or present_days > working_days:
        raise ValueError("Invalid number of present days")

    hra = basic_salary * 0.20
    da = basic_salary * 0.10
    pf = basic_salary * 0.12

    daily_salary = basic_salary / working_days

    earned_basic = daily_salary * present_days
    earned_hra = (hra / working_days) * present_days
    earned_da = (da / working_days) * present_days

    gross_salary = earned_basic + earned_hra + earned_da

    # BUG_001: Prevent negative net salary
    net_salary = max(0, gross_salary - pf)

    return {
        "basic": round(earned_basic, 2),
        "hra": round(earned_hra, 2),
        "da": round(earned_da, 2),
        "gross": round(gross_salary, 2),
        "pf": round(pf, 2),
        "net": round(net_salary, 2)
    }