from financial_ai_planner.financial_profile import FinancialProfile
from financial_ai_planner.financial_calculator import (
    calculate_monthly_savings,
    calculate_required_monthly_savings,
    check_financial_health
)

profile = FinancialProfile(
    name = "Rahul",
    monthly_income = 40000,
    monthly_expenses = 25000,
    current_savings = 100000,
    financial_goal = "Higher education",
    goal_amount = 300000,
    goal_months = 24,
)

print(profile)

monthly_savings = calculate_monthly_savings(
    profile.monthly_income,
    profile.monthly_expenses
)

print("Monthly Savings : ", monthly_savings)

required_savings = calculate_required_monthly_savings(
    profile.current_savings,
    profile.goal_amount,
    profile.goal_months
)

print("Required Monthly Savings : ", required_savings)

if monthly_savings >= required_savings:
    print("Your financial goal is achievable!")
else:
    print("Your financial goal is not achievable with your current savings.")

financial_status = check_financial_health(
    profile.monthly_income,
    profile.monthly_expenses
)

print("Financial Status : ", financial_status)