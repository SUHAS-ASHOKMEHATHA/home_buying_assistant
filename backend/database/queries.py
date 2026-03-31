# database/queries.py

from database.db import get_connection


# ==============================
# USER QUERIES
# ==============================

def create_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO users (email, password)
    VALUES (%s, %s)
    RETURNING id;
    """

    cursor.execute(query, (email, password))
    user_id = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    conn.close()

    return user_id


def get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE email = %s"

    cursor.execute(query, (email,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user


# ==============================
# DOCUMENT QUERIES
# ==============================

def save_document(user_id, file_path, data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO documents 
    (user_id, file_path, loan_amount, interest_rate, monthly_payment, term_years)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(query, (
        user_id,
        file_path,
        data.get("loan_amount"),
        data.get("interest_rate"),
        data.get("monthly_payment"),
        data.get("loan_term")
    ))

    conn.commit()
    cursor.close()
    conn.close()


# ==============================
# QUOTE QUERIES
# ==============================

def save_quotes(user_id, quotes):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO loan_quotes 
    (user_id, loan_amount, interest_rate, term_years, monthly_payment, agent_id)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    for q in quotes:
        cursor.execute(query, (
            user_id,
            q["loan_amount"],
            q["interest_rate"],
            q["term_years"],
            q["monthly_payment"],
            q["agent_id"]
        ))

    conn.commit()
    cursor.close()
    conn.close()


# ==============================
# AGENT QUERIES
# ==============================

def get_agent(agent_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM agents WHERE id = %s"

    cursor.execute(query, (agent_id,))
    agent = cursor.fetchone()

    cursor.close()
    conn.close()

    return agent