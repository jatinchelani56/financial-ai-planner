from financial_ai_planner.financial_calculator import (
    calculate_monthly_savings,
    calculate_required_monthly_savings,
    check_financial_health,
    calculate_inflation_adjusted_goal,
    calculate_inflation_adjusted_monthly_savings,
    calculate_future_value,
    calculate_monthly_investment_future_value,
    check_inflation_adjusted_goal_feasibility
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

def test_calculate_inflation_adjusted_goal():
    result = calculate_inflation_adjusted_goal(300000, 6, 24)

    assert round(result, 2) == 337080.00

def test_calculate_inflation_adjusted_monthly_savings():
    result = calculate_inflation_adjusted_monthly_savings(100000, 300000, 6, 24)

    assert round(result, 2) == 9878.33

def test_calculate_future_value():
    result = calculate_future_value(100000, 8, 24)

    assert round(result, 2) == 116640.00

def test_calculate_monthly_investment_future_value():
    result = calculate_monthly_investment_future_value(5000, 8, 24)

    assert round(result, 2) == 129312.42

def test_check_inflation_adjusted_goal_feasibility():
    result = check_inflation_adjusted_goal_feasibility(
        100000, 10000, 6, 8, 300000, 24
    )

    assert round(result["future_goal"], 2) == 337080.00
    assert result["achievable"] is True
    assert result["surplus_or_shortfall"] > 0