# routes/predict.py

from flask import Blueprint, request, jsonify
from services.prediction_service import predict_loan

predict_bp = Blueprint("predict", __name__)


@predict_bp.route("/", methods=["POST"])
def predict():
    """
    Loan prediction endpoint
    """

    try:
        # ==============================
        # 📥 GET REQUEST DATA
        # ==============================
        data = request.get_json()

        if not data:
            return jsonify({"error": "No data provided"}), 400

        features = data.get("features")

        if not features:
            return jsonify({"error": "Features are required"}), 400

        if not isinstance(features, list):
            return jsonify({"error": "Features must be a list"}), 400

        # ==============================
        # 🤖 CALL ML SERVICE
        # ==============================
        result = predict_loan(features)   # ✅ already returns dict

        # ==============================
        # 📤 RETURN RESPONSE DIRECTLY
        # ==============================
        return jsonify(result), 200

    except Exception as e:
        print("❌ ROUTE ERROR:", str(e))

        return jsonify({
            "prediction": "Error",
            "code": -1,
            "message": str(e)
        }), 500