from pydantic import BaseModel, Field

class MortgageRequest(BaseModel):
    loan_amount: float = Field(..., gt=0)
    down_payment: float = Field(0, ge=0)
    loan_term_years: int = Field(..., gt=0)
    annual_interest: float = Field(..., ge=0)

class MortgageResponse(BaseModel):
    monthly_payment: float