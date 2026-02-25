"""
=============================================================
 Phase 4: SQL Analysis
 Bank Customer Churn Analytics Project
=============================================================
 Creates SQLite database, loads cleaned data, and runs
 5 key analytical queries.
"""

import pandas as pd
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("  PHASE 4 — SQL ANALYSIS")
print("=" * 60)

# ----------------------------------------------------------
# 1. CREATE DATABASE & LOAD DATA
# ----------------------------------------------------------
db_path = os.path.join(BASE_DIR, 'data', 'processed', 'bank_analytics.db')
csv_path = os.path.join(BASE_DIR, 'data', 'processed', 'bank_churn_clean.csv')

df = pd.read_csv(csv_path)
conn = sqlite3.connect(db_path)
df.to_sql('customers', conn, if_exists='replace', index=False)

print(f"\n✅ Database created: {db_path}")
print(f"   Table 'customers' loaded with {len(df):,} rows")

# ----------------------------------------------------------
# Helper to run & display queries
# ----------------------------------------------------------
def run_query(title, sql):
    print(f"\n{'─' * 60}")
    print(f"  📋 {title}")
    print(f"{'─' * 60}")
    print(f"  SQL:\n  {sql.strip()}\n")
    result = pd.read_sql_query(sql, conn)
    print(result.to_string(index=False))
    return result

# ----------------------------------------------------------
# QUERY 1: Churn Rate by Geography
# ----------------------------------------------------------
q1 = """
SELECT
    Geography,
    COUNT(*) AS TotalCustomers,
    SUM(Churned) AS ChurnedCustomers,
    ROUND(100.0 * SUM(Churned) / COUNT(*), 2) AS ChurnRate_Pct
FROM customers
GROUP BY Geography
ORDER BY ChurnRate_Pct DESC;
"""
run_query("Churn Rate by Geography", q1)

# ----------------------------------------------------------
# QUERY 2: Average Balance of Churned vs Stayed
# ----------------------------------------------------------
q2 = """
SELECT
    CASE WHEN Churned = 1 THEN 'Churned' ELSE 'Stayed' END AS Status,
    COUNT(*) AS TotalCount,
    ROUND(AVG(Balance), 2) AS AvgBalance,
    ROUND(AVG(CreditScore), 2) AS AvgCreditScore,
    ROUND(AVG(Age), 1) AS AvgAge,
    ROUND(AVG(Tenure), 1) AS AvgTenure
FROM customers
GROUP BY Churned;
"""
run_query("Average Metrics: Churned vs Stayed", q2)

# ----------------------------------------------------------
# QUERY 3: High-Risk Customer Profile
# ----------------------------------------------------------
q3 = """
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
"""
run_query("High-Risk Customer Segments (Top 15)", q3)

# ----------------------------------------------------------
# QUERY 4: Revenue at Risk
# ----------------------------------------------------------
q4 = """
SELECT
    Geography,
    SUM(CASE WHEN Churned = 1 THEN Balance ELSE 0 END) AS BalanceLost,
    COUNT(CASE WHEN Churned = 1 THEN 1 END) AS ChurnedCount,
    ROUND(AVG(CASE WHEN Churned = 1 THEN EstimatedSalary END), 2) AS AvgSalaryLost
FROM customers
GROUP BY Geography
ORDER BY BalanceLost DESC;
"""
run_query("Revenue at Risk by Country", q4)

# ----------------------------------------------------------
# QUERY 5: Active vs Inactive Member Churn
# ----------------------------------------------------------
q5 = """
SELECT
    CASE WHEN IsActiveMember = 1 THEN 'Active' ELSE 'Inactive' END AS MemberStatus,
    Gender,
    COUNT(*) AS Total,
    SUM(Churned) AS Churned,
    ROUND(100.0 * SUM(Churned) / COUNT(*), 2) AS ChurnRate_Pct
FROM customers
GROUP BY IsActiveMember, Gender
ORDER BY ChurnRate_Pct DESC;
"""
run_query("Active vs Inactive Member Churn by Gender", q5)

# ----------------------------------------------------------
# EXPORT QUERY RESULTS AS CSV
# ----------------------------------------------------------
print(f"\n{'─' * 60}")
print("  💾 Exporting query results...")

queries = {
    'churn_by_geography.csv': q1,
    'churned_vs_stayed.csv': q2,
    'high_risk_segments.csv': q3,
    'revenue_at_risk.csv': q4,
    'activity_churn.csv': q5,
}

sql_dir = os.path.join(BASE_DIR, 'sql')
for filename, sql in queries.items():
    result = pd.read_sql_query(sql, conn)
    result.to_csv(os.path.join(sql_dir, filename), index=False)
    print(f"   ✅ {filename}")

conn.close()

print(f"\n{'=' * 60}")
print("  PHASE 4 COMPLETE — SQL ANALYSIS DONE")
print(f"{'=' * 60}")
print("✅ Phase 4 Complete!")
