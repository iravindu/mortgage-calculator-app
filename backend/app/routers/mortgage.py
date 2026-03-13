from fastapi import APIRouter
from app.schemas.mortgage import MortgageRequest, MortgageResponse
from app.services.mortgage_service import calculate_monthly_payment

router = APIRouter()


@router.post("/mortgage", response_model=MortgageResponse)
def calculate_mortgage(data: MortgageRequest):

    payment = calculate_monthly_payment(
        data.loan_amount,
        data.down_payment,
        data.loan_term_years,
        data.annual_interest,
    )

    return {"monthly_payment": payment}