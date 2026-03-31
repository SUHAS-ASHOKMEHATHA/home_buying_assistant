# config.py

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """
    Base configuration (shared across environments)
    """

    # ==============================
    # 🔑 SECURITY
    # ==============================
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")

    # ==============================
    # 🔑 API KEYS
    # ==============================
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    # ==============================
    # 🗄️ DATABASE
    # ==============================
    DATABASE_URL = os.getenv("DATABASE_URL")

    # ==============================
    # 📂 FILE UPLOAD
    # ==============================
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    UPLOAD_FOLDER = os.getenv(
        "UPLOAD_FOLDER",
        os.path.join(BASE_DIR, "uploads")
    )

    MAX_CONTENT_LENGTH = int(
        os.getenv("MAX_CONTENT_LENGTH", 16 * 1024 * 1024)
    )

    # ==============================
    # ⚙️ GENERAL SETTINGS
    # ==============================
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True

    # ==============================
    # 🛡️ SECURITY FLAGS
    # ==============================
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # ==============================
    # 🔄 ENVIRONMENT
    # ==============================
    ENV = os.getenv("FLASK_ENV", "development")


# ==============================
# 🧪 DEVELOPMENT CONFIG
# ==============================
class DevelopmentConfig(Config):
    DEBUG = True


# ==============================
# 🚀 PRODUCTION CONFIG
# ==============================
class ProductionConfig(Config):
    DEBUG = False

    # Stronger security in production
    SESSION_COOKIE_SECURE = True