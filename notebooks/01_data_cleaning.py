"""
=============================================================
 Phase 2: Data Cleaning & Feature Engineering
 Bank Customer Churn Analytics Project
=============================================================
 This script loads the raw bank_churn.csv, cleans it,
 engineers new features, and saves the result.
"""

import pandas as pd
import numpy as np
import os

# ----------------------------------------------------------
# 1. LOAD RAW DATA
# ----------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw_path = os.path.join(BASE_DIR, 'data', 'raw', 'bank_churn.csv')
df = pd.read_csv(raw_path)

print("=" * 60)
print("  PHASE 2 — DATA CLEANING & FEATURE ENGINEERING")
print("=" * 60)

print("\n📥 Raw Data Loaded")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"   Columns: {list(df.columns)}")

# ----------------------------------------------------------
# 2. INSPECT DATA
# ----------------------------------------------------------
print("\n📊 Data Types:")
print(df.dtypes.to_string())

print("\n🔍 Missing Values:")
missing = df.isnull().sum()
print(missing[missing > 0].to_string() if missing.sum() > 0 else "   None — dataset is complete!")

print("\n📈 Basic Statistics:")
print(df.describe().round(2).to_string())

# ----------------------------------------------------------
# 3. DROP UNNECESSARY COLUMNS
# ----------------------------------------------------------
# RowNumber, CustomerId, and Surname are identifiers — not useful for analysis
df_clean = df.drop(columns=['RowNumber', 'CustomerId', 'Surname'])
print(f"\n🧹 Dropped identifier columns: RowNumber, CustomerId, Surname")
print(f"   New shape: {df_clean.shape}")

# ----------------------------------------------------------
# 4. RENAME TARGET COLUMN
# ----------------------------------------------------------
df_clean = df_clean.rename(columns={'Exited': 'Churned'})
print("✏️  Renamed 'Exited' → 'Churned' for clarity")

# ----------------------------------------------------------
# 5. FEATURE ENGINEERING
# ----------------------------------------------------------

# 5a. Age Groups
df_clean['AgeGroup'] = pd.cut(
    df_clean['Age'],
    bins=[0, 30, 40, 50, 60, 100],
    labels=['18-30', '31-40', '41-50', '51-60', '60+']
)
print("✅ Created 'AgeGroup' column")

# 5b. Balance Categories
df_clean['BalanceCategory'] = pd.cut(
    df_clean['Balance'],
    bins=[-1, 0, 50000, 100000, 200000, float('inf')],
    labels=['Zero Balance', 'Low', 'Medium', 'High', 'Very High']
)
print("✅ Created 'BalanceCategory' column")

# 5c. Credit Score Rating
def credit_rating(score):
    if score >= 750:
        return 'Excellent'
    elif score >= 700:
        return 'Good'
    elif score >= 650:
        return 'Fair'
    else:
        return 'Poor'

df_clean['CreditRating'] = df_clean['CreditScore'].apply(credit_rating)
print("✅ Created 'CreditRating' column")

# 5d. Salary Bracket
df_clean['SalaryBracket'] = pd.cut(
    df_clean['EstimatedSalary'],
    bins=[0, 50000, 100000, 150000, 200000],
    labels=['Low', 'Medium', 'High', 'Very High']
)
print("✅ Created 'SalaryBracket' column")

# ----------------------------------------------------------
# 6. QUICK VALIDATION
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("  VALIDATION SUMMARY")
print("=" * 60)

print(f"\n   Total Customers:  {len(df_clean):,}")
print(f"   Churned:          {df_clean['Churned'].sum():,} ({df_clean['Churned'].mean()*100:.1f}%)")
print(f"   Retained:         {(df_clean['Churned']==0).sum():,} ({(1-df_clean['Churned'].mean())*100:.1f}%)")

print(f"\n   Geography Distribution:")
for geo, count in df_clean['Geography'].value_counts().items():
    print(f"     {geo}: {count:,} ({count/len(df_clean)*100:.1f}%)")

print(f"\n   Age Group Distribution:")
for age_g, count in df_clean['AgeGroup'].value_counts().sort_index().items():
    churn_rate = df_clean[df_clean['AgeGroup']==age_g]['Churned'].mean()*100
    print(f"     {age_g}: {count:,} customers — {churn_rate:.1f}% churn rate")

print(f"\n   Credit Rating Distribution:")
for cr, count in df_clean['CreditRating'].value_counts().items():
    print(f"     {cr}: {count:,}")

# ----------------------------------------------------------
# 7. SAVE CLEANED DATA
# ----------------------------------------------------------
output_path = os.path.join(BASE_DIR, 'data', 'processed', 'bank_churn_clean.csv')
df_clean.to_csv(output_path, index=False)

print(f"\n💾 Cleaned data saved to: {output_path}")
print(f"   Final shape: {df_clean.shape[0]} rows × {df_clean.shape[1]} columns")
print(f"   Columns: {list(df_clean.columns)}")
print("\n✅ Phase 2 Complete!")
