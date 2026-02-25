"""
=============================================================
 Phase 3B: Customer Segmentation & Risk Scoring
 Bank Customer Churn Analytics Project
=============================================================
 Creates customer risk segments and exports for Power BI.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
import warnings
warnings.filterwarnings('ignore')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(BASE_DIR, 'reports')

df = pd.read_csv(os.path.join(BASE_DIR, 'data', 'processed', 'bank_churn_clean.csv'))

print("=" * 60)
print("  PHASE 3B — CUSTOMER SEGMENTATION & RISK SCORING")
print("=" * 60)

# ----------------------------------------------------------
# 1. CHURN RISK SCORE
# ----------------------------------------------------------
print("\n🎯 Calculating Churn Risk Scores...")

# Normalize age factor (higher age = higher risk for 40+)
age_risk = np.where(df['Age'] > 50, 0.35,
           np.where(df['Age'] > 40, 0.25,
           np.where(df['Age'] > 30, 0.10, 0.05)))

# Activity factor
activity_risk = np.where(df['IsActiveMember'] == 0, 0.30, 0.05)

# Balance factor (zero balance = slight risk)
balance_risk = np.where(df['Balance'] == 0, 0.15, 0.05)

# Geography factor
geo_risk = np.where(df['Geography'] == 'Germany', 0.20, 0.05)

# Products factor (3-4 products = very high risk)
prod_risk = np.where(df['NumOfProducts'] >= 3, 0.35,
            np.where(df['NumOfProducts'] == 1, 0.10, 0.05))

# Combined risk score (0 to 100)
df['ChurnRiskScore'] = ((age_risk + activity_risk + balance_risk + geo_risk + prod_risk) * 100 / 1.35).round(1)

# Risk categories
df['RiskCategory'] = pd.cut(
    df['ChurnRiskScore'],
    bins=[0, 25, 50, 75, 100],
    labels=['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
)

print("   Risk Score Distribution:")
for cat, count in df['RiskCategory'].value_counts().sort_index().items():
    actual_churn = df[df['RiskCategory'] == cat]['Churned'].mean() * 100
    print(f"     {cat}: {count:,} customers — Actual Churn: {actual_churn:.1f}%")

# ----------------------------------------------------------
# 2. CUSTOMER VALUE SEGMENTS
# ----------------------------------------------------------
print("\n💎 Creating Customer Value Segments...")

df['CustomerValue'] = pd.cut(
    df['Balance'] + df['EstimatedSalary'] * 0.1,
    bins=[0, 20000, 80000, 150000, float('inf')],
    labels=['Basic', 'Standard', 'Premium', 'VIP']
)

value_analysis = df.groupby('CustomerValue').agg({
    'Churned': ['mean', 'sum', 'count'],
    'Balance': 'mean',
    'EstimatedSalary': 'mean'
}).round(2)

print(value_analysis.to_string())

# ----------------------------------------------------------
# 3. RISK MATRIX VISUALIZATION
# ----------------------------------------------------------
print("\n📊 Generating Risk Matrix...")

fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Left: Risk Category Distribution
risk_counts = df['RiskCategory'].value_counts().sort_index()
risk_colors = ['#4CAF50', '#FFC107', '#FF9800', '#F44336']
bars = axes[0].bar(risk_counts.index.astype(str), risk_counts.values,
                   color=risk_colors, edgecolor='white', linewidth=1.5)
axes[0].set_title('Customer Risk Distribution', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Number of Customers', fontsize=12)
for bar, val in zip(bars, risk_counts.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
                 f'{val:,}', ha='center', fontsize=11, fontweight='bold')
axes[0].spines['top'].set_visible(False)
axes[0].spines['right'].set_visible(False)

# Right: Actual Churn Rate by Risk Category
risk_churn = df.groupby('RiskCategory')['Churned'].mean() * 100
bars2 = axes[1].bar(risk_churn.index.astype(str), risk_churn.values,
                    color=risk_colors, edgecolor='white', linewidth=1.5)
axes[1].set_title('Actual Churn Rate by Risk Category', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Churn Rate (%)', fontsize=12)
for bar, val in zip(bars2, risk_churn.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f'{val:.1f}%', ha='center', fontsize=11, fontweight='bold')
axes[1].spines['top'].set_visible(False)
axes[1].spines['right'].set_visible(False)

fig.suptitle('Bank Customer Churn Risk Analysis', fontsize=16, fontweight='bold', y=1.02)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'risk_matrix.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ Saved: risk_matrix.png")

# ----------------------------------------------------------
# 4. EXPORT SEGMENTED DATA FOR POWER BI
# ----------------------------------------------------------
output_path = os.path.join(BASE_DIR, 'data', 'processed', 'bank_churn_segmented.csv')
df.to_csv(output_path, index=False)
print(f"\n💾 Segmented data saved: {output_path}")
print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"   New columns: ChurnRiskScore, RiskCategory, CustomerValue")

print(f"\n{'=' * 60}")
print("  PHASE 3B COMPLETE — SEGMENTATION DONE")
print(f"{'=' * 60}")
print("✅ Phase 3B Complete!")
