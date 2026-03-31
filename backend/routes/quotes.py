# routes/quotes.py

from flask import Blueprint, request, jsonify
from services.quote_service import calculate_quotes

quotes_bp = Blueprint("quotes", __name__)


@quotes_bp.route("/", methods=["POST"])
def get_quotes():
    """
    Generate mortgage quotes based on credit score and loan amount
    """

    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Request body is required"}), 400

        credit_score = data.get("credit_score")
        loan_amount = data.get("loan_amount")

        # ============================
        # ✅ VALIDATION
        # ============================

        if credit_score is None or loan_amount is None:
            return jsonify({
                "error": "credit_score and loan_amount are required"
            }), 400

        if not (300 <= int(credit_score) <= 850):
            return jsonify({
                "error": "Credit score must be between 300 and 850"
            }), 400

        if float(loan_amount) <= 0:
            return jsonify({
                "error": "Loan amount must be greater than 0"
            }), 400

        # ============================
        # 📊 GENERATE QUOTES
        # ============================

        quotes = calculate_quotes(
            credit_score=int(credit_score),
            loan_amount=float(loan_amount)
        )

        # ============================
        # ✅ RESPONSE
        # ============================

        return jsonify({
            "message": "Quotes generated successfully",
            "input": {
                "credit_score": credit_score,
                "loan_amount": loan_amount
            },
            "quotes": quotes
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500