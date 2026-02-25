-- =============================================================
--  Bank Customer Churn Analytics — Churn Analysis Queries
-- =============================================================

-- QUERY 1: Churn Rate by Geography
SELECT
    Geography,
    COUNT(*) AS TotalCustomers,
    SUM(Churned) AS ChurnedCustomers,
    ROUND(100.0 * SUM(Churned) / COUNT(*), 2) AS ChurnRate_Pct
FROM customers
GROUP BY Geography
ORDER BY ChurnRate_Pct DESC;

-- QUERY 2: Average Metrics — Churned vs Stayed
SELECT
    CASE WHEN Churned = 1 THEN 'Churned' ELSE 'Stayed' END AS Status,
    COUNT(*) AS TotalCount,
    ROUND(AVG(Balance), 2) AS AvgBalance,
    ROUND(AVG(CreditScore), 2) AS AvgCreditScore,
    ROUND(AVG(Age), 1) AS AvgAge,
    ROUND(AVG(Tenure), 1) AS AvgTenure
FROM customers
GROUP BY Churned;

-- QUERY 3: High-Risk Customer Segments
SELECT
    AgeGroup,
    CreditRating,
    Geography,
    COUNT(*) AS CustomerCount,
    ROUND(100.0 * SUM(Churned) / COUNT(*), 2) AS ChurnRate_Pct
FROM customers
GROUP BY AgeGroup, CreditRating, Geography
HAVING COUNT(*) > 30
ORDER BY ChurnRate_Pct DESC
LIMIT 15;
