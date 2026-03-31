-- USERS TABLE
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- AGENTS TABLE
CREATE TABLE IF NOT EXISTS agents (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    photo_url TEXT
);

-- DOCUMENTS TABLE (PDF uploads)
CREATE TABLE IF NOT EXISTS documents (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    file_path TEXT,
    loan_amount NUMERIC,
    interest_rate NUMERIC,
    monthly_payment NUMERIC,
    term_years INTEGER,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- LOAN QUOTES TABLE
CREATE TABLE IF NOT EXISTS loan_quotes (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    loan_amount NUMERIC,
    interest_rate NUMERIC,
    term_years INTEGER,
    monthly_payment NUMERIC,
    agent_id INTEGER REFERENCES agents(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);