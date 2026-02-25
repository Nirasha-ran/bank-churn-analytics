-- =============================================================
--  Bank Customer Churn Analytics — Revenue & Risk Queries
-- =============================================================

-- QUERY 4: Revenue at Risk by Country
SELECT
    Geography,
    SUM(CASE WHEN Churned = 1 THEN Balance ELSE 0 END) AS BalanceLost,
    COUNT(CASE WHEN Churned = 1 THEN 1 END) AS ChurnedCount,
    ROUND(AVG(CASE WHEN Churned = 1 THEN EstimatedSalary END), 2) AS AvgSalaryLost
FROM customers
GROUP BY Geography
ORDER BY BalanceLost DESC;

-- QUERY 5: Active vs Inactive Member Churn by Gender
SELECT
    CASE WHEN IsActiveMember = 1 THEN 'Active' ELSE 'Inactive' END AS MemberStatus,
    Gender,
    COUNT(*) AS Total,
    SUM(Churned) AS Churned,
    ROUND(100.0 * SUM(Churned) / COUNT(*), 2) AS ChurnRate_Pct
FROM customers
GROUP BY IsActiveMember, Gender
ORDER BY ChurnRate_Pct DESC;

-- BONUS: Customer Lifetime Value Proxy
SELECT
    AgeGroup,
    ROUND(AVG(Balance), 2) AS AvgBalance,
    ROUND(AVG(EstimatedSalary), 2) AS AvgSalary,
    ROUND(AVG(Tenure), 1) AS AvgTenure,
    ROUND(100.0 * SUM(Churned) / COUNT(*), 2) AS ChurnRate_Pct,
    COUNT(*) AS Segment_Size
FROM customers
GROUP BY AgeGroup
ORDER BY AvgBalance DESC;
