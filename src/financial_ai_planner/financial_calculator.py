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