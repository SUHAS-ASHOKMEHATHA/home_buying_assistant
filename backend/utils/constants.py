# utils/constants.py

# Credit score limits
MIN_CREDIT_SCORE = 300
MAX_CREDIT_SCORE = 850

# Loan limits
MIN_LOAN_AMOUNT = 1000
MAX_LOAN_AMOUNT = 10000000

# Allowed file types
ALLOWED_FILE_TYPES = {"pdf"}

# Default interest rates (for reference)
BASE_RATES = {
    "excellent": 5.0,
    "good": 5.5,
    "average": 6.2,
    "poor": 7.5
}

# API messages
ERROR_MESSAGES = {
    "invalid_credit_score": "Credit score must be between 300 and 850",
    "invalid_loan_amount": "Loan amount must be greater than 0",
    "file_type": "Only PDF files are allowed"
}