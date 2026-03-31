# routes/user.py

from flask import Blueprint, request, jsonify

user_bp = Blueprint("user", __name__)

# Temporary in-memory storage
users = []


@user_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    # check existing user
    for user in users:
        if user["email"] == email:
            return jsonify({"error": "User already exists"}), 400

    users.append({
        "email": email,
        "password": password
    })

    return jsonify({"message": "User registered successfully"})


@user_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    for user in users:
        if user["email"] == email and user["password"] == password:
            return jsonify({"message": "Login successful"})

    return jsonify({"error": "Invalid credentials"}), 401