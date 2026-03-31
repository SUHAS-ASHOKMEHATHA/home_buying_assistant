# utils/validators.py

from utils.constants import MIN_CREDIT_SCORE, MAX_CREDIT_SCORE


def validate_credit_score(score):
    try:
        score = int(score)
        return MIN_CREDIT_SCORE <= score <= MAX_CREDIT_SCORE
    except:
        return False


def validate_loan_amount(amount):
    try:
        amount = float(amount)
        return amount > 0
    except:
        return False


def validate_email(email):
    return "@" in email and "." in email


def validate_password(password):
    return len(password) >= 6


def validate_features(features):
    """
    Validate ML model input
    """
    if not isinstance(features, list):
        return False

    if len(features) == 0:
        return False

    return True