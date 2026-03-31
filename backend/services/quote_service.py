# services/quote_service.py


def calculate_quotes(credit_score, loan_amount):
    """
    Generate mortgage quotes based on credit score
    """

    try:
        # 🎯 Determine base interest rate
        if credit_score >= 750:
            base_rate = 5.0
        elif credit_score >= 700:
            base_rate = 5.5
        elif credit_score >= 650:
            base_rate = 6.2
        else:
            base_rate = 7.5

        # 📊 Generate multiple options
        quotes = [
            build_quote(loan_amount, base_rate, 30, agent_id=1),
            build_quote(loan_amount, base_rate - 0.3, 20, agent_id=2),
            build_quote(loan_amount, base_rate - 0.5, 15, agent_id=3)
        ]

        return quotes

    except Exception as e:
        return {"error": str(e)}


def build_quote(loan_amount, rate, term_years, agent_id):
    """
    Calculate EMI and build quote object
    """

    monthly_rate = rate / 100 / 12
    months = term_years * 12

    # EMI Formula
    emi = (loan_amount * monthly_rate * (1 + monthly_rate) ** months) / \
          ((1 + monthly_rate) ** months - 1)

    return {
        "loan_amount": loan_amount,
        "interest_rate": round(rate, 2),
        "term_years": term_years,
        "monthly_payment": round(emi, 2),
        "agent_id": agent_id
    }