def calculate_monthly_savings(income, expenses):
    savings = income - expenses

    return savings


def calculate_required_monthly_savings(
    current_savings,
    goal_amount,
    goal_months
):
    remaining_amount = goal_amount - current_savings

    if remaining_amount <= 0:
        return 0

    required_savings = remaining_amount / goal_months

    return required_savings


def check_financial_health(income, expenses):
    if expenses > income:
        return "Overspending"

    elif expenses == income:
        return "No savings"

    else:
        return "Saving"


def calculate_inflation_adjusted_goal(
    goal_amount,
    annual_inflation_rate,
    goal_months
):
    annual_rate = annual_inflation_rate / 100
    years = goal_months / 12

    future_goal_amount = goal_amount * (1 + annual_rate) ** years

    return future_goal_amount


def calculate_inflation_adjusted_monthly_savings(
    current_savings,
    goal_amount,
    annual_inflation_rate,
    goal_months
):
    future_goal = calculate_inflation_adjusted_goal(
        goal_amount,
        annual_inflation_rate,
        goal_months
    )

    remaining_amount = future_goal - current_savings

    if remaining_amount <= 0:
        return 0

    required_monthly_savings = remaining_amount / goal_months

    return required_monthly_savings


def calculate_future_value(
    current_amount,
    annual_return_rate,
    months
):
    annual_rate = annual_return_rate / 100

    years = months / 12

    future_value = current_amount * (1 + annual_rate) ** years

    return future_value


def calculate_monthly_investment_future_value(
    monthly_investment,
    annual_return_rate,
    months
):
    if annual_return_rate == 0:
        return monthly_investment * months

    annual_rate = annual_return_rate / 100

    monthly_rate = (1 + annual_rate) ** (1 / 12) - 1

    future_value = monthly_investment * (
        ((1 + monthly_rate) ** months - 1) / monthly_rate
    )

    return future_value


def check_inflation_adjusted_goal_feasibility(
    current_savings,
    monthly_investment,
    annual_inflation_rate,
    annual_return_rate,
    goal_amount,
    goal_months
):
    future_goal = calculate_inflation_adjusted_goal(
        goal_amount,
        annual_inflation_rate,
        goal_months
    )

    future_savings = calculate_future_value(
        current_savings,
        annual_return_rate,
        goal_months
    )

    future_investments = calculate_monthly_investment_future_value(
        monthly_investment,
        annual_return_rate,
        goal_months
    )

    total_future_savings = future_savings + future_investments

    surplus_or_shortfall = total_future_savings - future_goal

    return {
        "future_goal" : future_goal,
        "future_savings" : future_savings,
        "future_investments" : future_investments,
        "total_future_savings" : total_future_savings,
        "surplus_or_shortfall" : surplus_or_shortfall,
        "achievable" : surplus_or_shortfall >= 0
    }