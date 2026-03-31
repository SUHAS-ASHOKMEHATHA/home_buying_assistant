# app.py

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os

from config import DevelopmentConfig
from routes import register_routes


def create_app():

    # ==============================
    # 📁 SET FRONTEND FOLDER
    # ==============================
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    FRONTEND_FOLDER = os.path.join(BASE_DIR, "../frontend")

    app = Flask(
        __name__,
        static_folder=FRONTEND_FOLDER,
        static_url_path=""
    )

    # ==============================
    # ⚙️ LOAD CONFIG
    # ==============================
    app.config.from_object(DevelopmentConfig)

    # ==============================
    # 🌐 ENABLE CORS
    # ==============================
    CORS(app)

    # ==============================
    # 🔗 REGISTER ROUTES
    # ==============================
    register_routes(app)

    # ==============================
    # 🧪 TEST GEMINI ROUTE (NEW)
    # ==============================
    @app.route("/test-ai")
    def test_ai():
        try:
            from backend.services.gemini_service import chat_with_ai

            result = chat_with_ai("What is home loan?")

            return jsonify({
                "status": "success",
                "response": result
            })

        except Exception as e:
            return jsonify({
                "status": "error",
                "message": str(e)
            }), 500

    # ==============================
    # 🏠 SERVE FRONTEND
    # ==============================
    @app.route("/")
    def serve_index():
        return send_from_directory(app.static_folder, "index.html")

    # Serve all frontend files (HTML, CSS, JS)
    @app.route("/<path:path>")
    def serve_static(path):
        return send_from_directory(app.static_folder, path)

    # ==============================
    # ❌ ERROR HANDLING
    # ==============================
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Route not found"}), 404

    @app.errorhandler(500)
    def server_error(error):
        return jsonify({"error": "Internal server error"}), 500

    return app


# ==============================
# 🚀 RUN APP
# ==============================

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)