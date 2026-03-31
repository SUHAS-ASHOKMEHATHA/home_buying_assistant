# utils/helpers.py

import datetime


def format_response(success=True, message="", data=None):
    """
    Standard API response format
    """
    return {
        "success": success,
        "message": message,
        "data": data
    }


def calculate_emi(loan_amount, rate, years):
    """
    Calculate EMI (used in quotes)
    """
    monthly_rate = rate / 100 / 12
    months = years * 12

    emi = (loan_amount * monthly_rate * (1 + monthly_rate) ** months) / \
          ((1 + monthly_rate) ** months - 1)

    return round(emi, 2)


def get_current_timestamp():
    return datetime.datetime.now()


def safe_float(value, default=0.0):
    try:
        return float(value)
    except:
        return default


def safe_int(value, default=0):
    try:
        return int(value)
    except:
        return default