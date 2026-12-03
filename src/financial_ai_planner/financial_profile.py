from pydantic import BaseModel, Field

class FinancialProfile(BaseModel):

    name: str = Field(min_length=2)

    monthly_income: float = Field(gt=0)

    monthly_expenses: float = Field(ge=0)

    current_savings: float = Field(ge=0)

    financial_goal: str = Field(min_length=3)

    goal_amount: float = Field(gt=0)

    goal_months: int = Field(gt=0)