# database/db.py

import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """
    Create PostgreSQL connection
    """

    try:
        conn = psycopg2.connect(
            os.getenv("DATABASE_URL")
        )
        return conn

    except Exception as e:
        print("Database connection error:", e)
        return None