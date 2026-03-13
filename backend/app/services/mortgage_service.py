def calculate_monthly_payment(loan_amount, down_payment, loan_term_years, annual_interest):

    principal = loan_amount - down_payment
    monthly_rate = annual_interest / 100 / 12
    months = loan_term_years * 12

    if monthly_rate == 0:
        return principal / months

    payment = principal * (
        monthly_rate * (1 + monthly_rate) ** months
    ) / ((1 + monthly_rate) ** months - 1)

    return payment