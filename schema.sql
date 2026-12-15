-- FinSight PostgreSQL schema
-- Run once against the database configured for the application.

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    amount NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
    category VARCHAR(100) NOT NULL,
    description VARCHAR(255) NOT NULL,
    payment_method VARCHAR(50) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date);
CREATE INDEX IF NOT EXISTS idx_transactions_category ON transactions(category);

CREATE TABLE IF NOT EXISTS income_records (
    income_id SERIAL PRIMARY KEY,
    income_date DATE NOT NULL,
    amount NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
    source VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    payment_method VARCHAR(50) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_income_records_date ON income_records(income_date);

CREATE TABLE IF NOT EXISTS budgets (
    budget_id SERIAL PRIMARY KEY,
    budget_month DATE NOT NULL,
    category VARCHAR(100) NOT NULL,
    budget_amount NUMERIC(12, 2) NOT NULL CHECK (budget_amount > 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_month_category UNIQUE (budget_month, category)
);

CREATE TABLE IF NOT EXISTS financial_goals (
    goal_id SERIAL PRIMARY KEY,
    goal_name VARCHAR(150) NOT NULL,
    target_amount NUMERIC(12, 2) NOT NULL CHECK (target_amount > 0),
    target_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS goal_contributions (
    contribution_id SERIAL PRIMARY KEY,
    goal_id INTEGER NOT NULL REFERENCES financial_goals(goal_id) ON DELETE CASCADE,
    amount NUMERIC(12, 2) NOT NULL CHECK (amount > 0),
    contribution_date DATE NOT NULL,
    note VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_goal_contributions_goal_id ON goal_contributions(goal_id);
