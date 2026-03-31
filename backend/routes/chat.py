from flask import Blueprint, request, jsonify

# ✅ CREATE BLUEPRINT FIRST
chat_bp = Blueprint("chat", __name__)

# ✅ IMPORT AFTER (safe order)
from backend.services.gemini_service import chat_with_ai
from backend.utils.helpers import format_response


# ==============================
# 🤖 CHAT ROUTE (UPGRADED)
# ==============================
@chat_bp.route("/", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        # ✅ Validate request
        if not data:
            return jsonify(format_response(False, "Request body is required")), 400

        user_message = data.get("message")

        if not user_message or not user_message.strip():
            return jsonify(format_response(False, "Message required")), 400

        user_message = user_message.strip()

        # ==============================
        # 🧠 OPTIONAL: SESSION SUPPORT
        # ==============================
        session_id = data.get("session_id", "default_user")

        # ==============================
        # 🤖 AI CALL (NO HARD RESTRICTION)
        # ==============================
        reply = chat_with_ai(user_message)

        if not reply:
            reply = "AI service not responding."

        # ==============================
        # ✅ SUCCESS RESPONSE
        # ==============================
        return jsonify(format_response(
            True,
            "Success",
            {
                "reply": reply,
                "session_id": session_id
            }
        ))

    except Exception as e:
        print("CHAT ERROR:", e)

        return jsonify(format_response(
            False,
            "Chat processing failed",
            {"error": str(e)}
        )), 500