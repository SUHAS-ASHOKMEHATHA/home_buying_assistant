# ==============================
# 🐍 BASE IMAGE
# ==============================
FROM python:3.11-slim

# ==============================
# 📁 SET WORKING DIRECTORY
# ==============================
WORKDIR /app

# ==============================
# ⚙️ ENV SETTINGS
# ==============================
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

# ==============================
# 📦 INSTALL SYSTEM DEPENDENCIES
# ==============================
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    libpq-dev \
    libffi-dev \
    poppler-utils \
    && rm -rf /var/lib/apt/lists/*

# ==============================
# 📄 COPY REQUIREMENTS FIRST
# ==============================
COPY requirements.txt .

# ==============================
# ⬆️ UPGRADE PIP + INSTALL DEPS
# ==============================
RUN pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt

# ==============================
# 📂 COPY PROJECT FILES
# ==============================
COPY . .

# ==============================
# 🌐 EXPOSE PORT
# ==============================
EXPOSE 8080

# ==============================
# 🚀 RUN APPLICATION (IMPORTANT FIX)
# ==============================
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "--threads", "4", "--timeout", "120", "app:app"]