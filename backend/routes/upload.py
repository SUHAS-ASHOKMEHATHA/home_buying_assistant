# routes/upload.py

import os
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from services.pdf_service import extract_loan_data

upload_bp = Blueprint("upload", __name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@upload_bp.route("/", methods=["POST"])
def upload_file():
    try:
        # ✅ Check file exists
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400

        file = request.files["file"]

        # ✅ Validate filename
        if file.filename == "":
            return jsonify({"error": "No selected file"}), 400

        # ✅ Validate file type
        if not allowed_file(file.filename):
            return jsonify({"error": "Only PDF files are allowed"}), 400

        # ✅ Secure filename
        filename = secure_filename(file.filename)

        # ✅ Ensure upload folder exists
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)

        filepath = os.path.join(UPLOAD_FOLDER, filename)

        # ✅ Save file
        file.save(filepath)

        # ============================
        # 🔍 PROCESS PDF (NEW)
        # ============================

        extracted_data = extract_loan_data(filepath)

        # ============================
        # ✅ RESPONSE
        # ============================

        return jsonify({
            "message": "File uploaded and processed successfully",
            "file_path": filepath,
            "extracted_data": extracted_data
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500