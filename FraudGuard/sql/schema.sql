CREATE DATABASE IF NOT EXISTS fraudguard;
USE fraudguard;

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id VARCHAR(30) PRIMARY KEY,
    amount DECIMAL(15,2) NOT NULL,
    narration TEXT NOT NULL,
    rule_score DECIMAL(6,4),
    nlp_probability DECIMAL(6,4),
    risk_score DECIMAL(6,4),
    risk_level VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_risk_level ON transactions(risk_level);
CREATE INDEX idx_created_at ON transactions(created_at);
