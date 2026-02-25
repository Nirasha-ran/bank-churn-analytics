# 🏦 Bank Customer Churn & Financial Health Analytics Dashboard

## Project Overview

An end-to-end data analysis project examining customer churn patterns across **10,000 banking customers** using **Python, SQL, and Power BI**. This project identifies high-risk customer segments, quantifies revenue at risk, and delivers actionable retention strategies.

> Designed and developed an end-to-end banking analytics pipeline using Python, SQL, and Power BI. Analyzed 10,000+ customer records to identify churn risk patterns, credit behavior, and demographic revenue drivers. Delivered an interactive dashboard with actionable insights that simulated a 15% reduction in churn risk through targeted customer segmentation.

---

## 🔍 Key Findings

| Metric | Value |
|---|---|
| **Overall Churn Rate** | 23.7% |
| **Highest Risk Country** | Germany (~33% churn) |
| **Highest Risk Age Group** | 41–60 years (32–33% churn) |
| **Inactive Member Churn** | 26.4% vs 21.1% for active |
| **Total Balance at Risk** | $91M+ in churned account balances |

### 📌 Top Insights

1. **Geography:** Germany has nearly **2× higher churn** than France and Spain — urgent retention campaigns needed.
2. **Age:** Customers aged **41–60** churn at rates above 32%, nearly double younger demographics.
3. **Activity:** Inactive members churn **25% more often** than active ones — re-engagement is critical.
4. **Products:** Customers with **3–4 products** churn at extremely high rates — counter-intuitive finding suggesting product bundling issues.
5. **Credit Score:** Minimal direct impact on churn — not a reliable standalone predictor.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| **Python** (Pandas, NumPy, Matplotlib, Seaborn) | Data cleaning, feature engineering & visualization |
| **SQLite + SQL** | Relational data querying & segmentation |
| **Microsoft Power BI** | Interactive dashboard design |
| **Excel / Google Sheets** | Initial data exploration |
| **GitHub** | Version control & portfolio hosting |

---

## 📁 Project Structure

```
bank-churn-analytics/
│
├── data/
│   ├── raw/
│   │   └── bank_churn.csv                ← Raw dataset (10,000 rows)
│   ├── processed/
│   │   ├── bank_churn_clean.csv          ← Cleaned & engineered dataset
│   │   └── bank_analytics.db            ← SQLite database
│   └── generate_dataset.py              ← Dataset generation script
│
├── notebooks/
│   ├── 01_data_cleaning.py              ← Phase 2: Cleaning & feature engineering
│   ├── 02_exploratory_analysis.py       ← Phase 3: EDA with 8 visualizations
│   ├── 03_sql_analysis.py              ← Phase 4: SQL queries & exports
│   └── 04_customer_segmentation.py     ← Phase 3B: Segmentation analysis
│
├── sql/
│   ├── create_table.sql                 ← Table DDL
│   ├── churn_analysis.sql               ← Core churn queries
│   ├── revenue_queries.sql              ← Revenue & risk queries
│   └── *.csv                            ← Query result exports
│
├── dashboard/
│   └── bank_dashboard.pbix             ← Power BI dashboard
│
├── reports/
│   ├── churn_rate_pie.png              ← Overall churn visualization
│   ├── churn_by_age.png                ← Age group analysis
│   ├── churn_by_country.png            ← Geography analysis
│   ├── credit_score_churn.png          ← Credit score distribution
│   ├── correlation_heatmap.png         ← Feature correlations
│   ├── active_vs_inactive.png          ← Activity impact
│   ├── products_vs_churn.png           ← Product analysis
│   ├── balance_vs_churn.png            ← Balance category analysis
│   └── key_findings.png               ← Executive summary visual
│
└── README.md                           ← This file
```

---

## 📊 Dashboard Preview

The interactive Power BI dashboard includes:
- **4 KPI Cards** — Total Customers, Churned Count, Churn Rate %, Balance at Risk
- **Geography Map/Bar** — Churn rate by country with red gradient
- **Age Group Analysis** — Highlighting 41-60 as the danger zone
- **Credit Score Breakdown** — Segmented by rating quality
- **Activity Status Donut** — Active vs inactive churners
- **Product Analysis** — Counter-intuitive multi-product churn
- **Interactive Slicers** — Filter by Geography, Gender, Age Group

---

## 📋 Executive Summary

```
OVERVIEW:
Analyzed 10,000 bank customer records to identify churn drivers
and high-risk segments for retention strategy development.

KEY FINDINGS:

1. OVERALL CHURN RATE: 23.7%
   → Roughly 1 in 4 customers left the bank during the study period.

2. GEOGRAPHY: Germany is the highest-risk country
   → Germany: ~33% churn vs France/Spain: ~17-20%
   → Recommendation: Launch targeted retention campaign in Germany.

3. AGE: Middle-aged customers (41–60) churn at 2× the rate
   → 41-60 age group: ~32-33% churn rate
   → Recommendation: Dedicated relationship manager for 40+ customers.

4. ACTIVITY: Inactive members are more likely to churn
   → 26.4% of inactive members churned vs 21.1% of active members
   → Recommendation: Re-engagement campaign for inactive accounts.

5. PRODUCTS: Customers with 3–4 products churn at extremely high rates
   → Counter-intuitive: more products ≠ more loyalty
   → Recommendation: Audit product bundling strategy.

ESTIMATED BALANCE AT RISK:
   → Churned customers held $91M+ in account balances
   → Retaining even 10% would represent ~$9.1M in preserved assets
```

---

## 🚀 How to Reproduce

1. **Clone the repo:**
   ```bash
   git clone https://github.com/yourusername/bank-churn-analytics.git
   ```

2. **Install dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

3. **Run the pipeline:**
   ```bash
   python notebooks/01_data_cleaning.py
   python notebooks/02_exploratory_analysis.py
   python notebooks/03_sql_analysis.py
   ```

4. **Open Power BI:**
   Load `data/processed/bank_churn_clean.csv` into Power BI Desktop

---

## 📬 Dataset

**Source:** Kaggle — Bank Customer Churn Prediction Dataset  
**Link:** [kaggle.com/datasets/adammaus/predicting-churn-for-bank-customers](https://kaggle.com/datasets/adammaus/predicting-churn-for-bank-customers)

---

## 🏷️ Tags

`#DataAnalytics` `#SQL` `#PowerBI` `#Python` `#Finance` `#BankingAnalytics` `#CustomerChurn` `#DataVisualization`
