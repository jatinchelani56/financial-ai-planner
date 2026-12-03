from financial_ai_planner.financial_calculator import (
    calculate_monthly_savings,
    calculate_required_monthly_savings,
    check_financial_health
)


def test_calculate_monthly_savings():
    result = calculate_monthly_savings(40000, 25000)

    assert result == 15000


def test_calculate_required_monthly_savings():
    result = calculate_required_monthly_savings(
        100000,
        300000,
        24
    )

    assert result == 200000 / 24


def test_check_financial_health():
    result = check_financial_health(40000, 25000)

    assert result == "Saving"