# wsgi.py

from app import app

# Entry point for production server (Gunicorn)
if __name__ == "__main__":
    app.run()