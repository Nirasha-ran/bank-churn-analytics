-- =============================================================
--  Bank Customer Churn Analytics — Table Creation
-- =============================================================

CREATE TABLE IF NOT EXISTS customers (
    CreditScore       INTEGER,
    Geography         TEXT,
    Gender            TEXT,
    Age               INTEGER,
    Tenure            INTEGER,
    Balance           REAL,
    NumOfProducts     INTEGER,
    HasCrCard         INTEGER,
    IsActiveMember    INTEGER,
    EstimatedSalary   REAL,
    Churned           INTEGER,
    AgeGroup          TEXT,
    BalanceCategory   TEXT,
    CreditRating      TEXT,
    SalaryBracket     TEXT
);
