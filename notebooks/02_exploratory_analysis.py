"""
=============================================================
 Phase 3: Exploratory Data Analysis (EDA)
 Bank Customer Churn Analytics Project
=============================================================
 Generates publication-quality charts and insights.
 All visualizations are saved to the reports/ folder.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

# ----------------------------------------------------------
# SETUP
# ----------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(BASE_DIR, 'reports')
os.makedirs(REPORTS_DIR, exist_ok=True)

# Load cleaned data
df = pd.read_csv(os.path.join(BASE_DIR, 'data', 'processed', 'bank_churn_clean.csv'))

# Style settings
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 12,
    'axes.titlesize': 16,
    'axes.titleweight': 'bold',
    'figure.facecolor': '#FAFAFA',
    'axes.facecolor': '#FAFAFA',
    'axes.grid': True,
    'grid.alpha': 0.3,
})

COLORS = {
    'primary': '#003366',
    'accent': '#1976D2',
    'danger': '#D32F2F',
    'success': '#388E3C',
    'warning': '#F57C00',
    'light_blue': '#E3F2FD',
    'palette': ['#1976D2', '#D32F2F', '#388E3C', '#F57C00', '#7B1FA2'],
}

print("=" * 60)
print("  PHASE 3 — EXPLORATORY DATA ANALYSIS")
print("=" * 60)
print(f"  Dataset: {df.shape[0]:,} rows × {df.shape[1]} columns")

# ==========================================================
# ANALYSIS 1: Overall Churn Rate (Pie Chart)
# ==========================================================
print("\n📊 Analysis 1: Overall Churn Rate...")

churn_counts = df['Churned'].value_counts()
churn_pct = df['Churned'].value_counts(normalize=True) * 100

fig, ax = plt.subplots(figsize=(8, 6))
wedges, texts, autotexts = ax.pie(
    churn_counts,
    labels=['Stayed', 'Churned'],
    colors=[COLORS['accent'], COLORS['danger']],
    autopct='%1.1f%%',
    startangle=90,
    textprops={'fontsize': 14, 'fontweight': 'bold'},
    explode=(0, 0.05),
    shadow=True
)
for autotext in autotexts:
    autotext.set_color('white')
ax.set_title('Bank Customer Churn Rate', fontsize=18, fontweight='bold', pad=20)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'churn_rate_pie.png'), dpi=150, bbox_inches='tight')
plt.close()
print(f"   Stayed: {churn_counts.get(0, 0):,} ({churn_pct.get(0, 0):.1f}%)")
print(f"   Churned: {churn_counts.get(1, 0):,} ({churn_pct.get(1, 0):.1f}%)")
print("   ✅ Saved: churn_rate_pie.png")

# ==========================================================
# ANALYSIS 2: Churn by Age Group (Bar Chart)
# ==========================================================
print("\n📊 Analysis 2: Churn by Age Group...")

age_churn = df.groupby('AgeGroup')['Churned'].mean() * 100

fig, ax = plt.subplots(figsize=(10, 6))
bar_colors = [COLORS['danger'] if v > 25 else COLORS['accent'] for v in age_churn.values]
bars = ax.bar(age_churn.index.astype(str), age_churn.values, color=bar_colors,
              edgecolor='white', linewidth=1.5, width=0.6)
ax.set_title('Churn Rate by Age Group (%)', fontsize=16, fontweight='bold')
ax.set_xlabel('Age Group', fontsize=13)
ax.set_ylabel('Churn Rate (%)', fontsize=13)
ax.set_ylim(0, max(age_churn.values) * 1.2)

for bar, val in zip(bars, age_churn.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.8,
            f'{val:.1f}%', ha='center', fontweight='bold', fontsize=12,
            color=COLORS['primary'])

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'churn_by_age.png'), dpi=150, bbox_inches='tight')
plt.close()

for age_g, rate in age_churn.items():
    print(f"   {age_g}: {rate:.1f}%")
print("   ✅ Saved: churn_by_age.png")

# ==========================================================
# ANALYSIS 3: Churn by Geography (Bar Chart)
# ==========================================================
print("\n📊 Analysis 3: Churn by Geography...")

geo_churn = df.groupby('Geography')['Churned'].agg(['sum', 'count', 'mean'])
geo_churn.columns = ['Churned', 'Total', 'ChurnRate']
geo_churn['ChurnRate'] = geo_churn['ChurnRate'] * 100
geo_churn = geo_churn.sort_values('ChurnRate', ascending=False)

fig, ax = plt.subplots(figsize=(9, 6))
colors = [COLORS['danger'], COLORS['warning'], COLORS['success']]
bars = ax.bar(geo_churn.index, geo_churn['ChurnRate'], color=colors,
              edgecolor='white', linewidth=1.5, width=0.5)
ax.set_title('Churn Rate by Country (%)', fontsize=16, fontweight='bold')
ax.set_xlabel('Country', fontsize=13)
ax.set_ylabel('Churn Rate (%)', fontsize=13)
ax.set_ylim(0, max(geo_churn['ChurnRate']) * 1.25)

for bar, val in zip(bars, geo_churn['ChurnRate']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold',
            color=COLORS['primary'])

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'churn_by_country.png'), dpi=150, bbox_inches='tight')
plt.close()

for geo, row in geo_churn.iterrows():
    print(f"   {geo}: {row['ChurnRate']:.1f}% ({int(row['Churned']):,} of {int(row['Total']):,})")
print("   ✅ Saved: churn_by_country.png")

# ==========================================================
# ANALYSIS 4: Credit Score vs Churn (Histogram + KDE)
# ==========================================================
print("\n📊 Analysis 4: Credit Score Distribution...")

fig, ax = plt.subplots(figsize=(10, 6))
for churned, color, label in [(0, COLORS['accent'], 'Stayed'), (1, COLORS['danger'], 'Churned')]:
    subset = df[df['Churned'] == churned]['CreditScore']
    ax.hist(subset, bins=30, alpha=0.6, color=color, label=label, edgecolor='white')
ax.set_title('Credit Score Distribution: Churned vs Stayed', fontsize=16, fontweight='bold')
ax.set_xlabel('Credit Score', fontsize=13)
ax.set_ylabel('Number of Customers', fontsize=13)
ax.legend(fontsize=12, framealpha=0.9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'credit_score_churn.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ Saved: credit_score_churn.png")

# ==========================================================
# ANALYSIS 5: Correlation Heatmap
# ==========================================================
print("\n📊 Analysis 5: Correlation Heatmap...")

numeric_cols = ['CreditScore', 'Age', 'Tenure', 'Balance',
                'NumOfProducts', 'HasCrCard', 'IsActiveMember',
                'EstimatedSalary', 'Churned']
correlation = df[numeric_cols].corr()

fig, ax = plt.subplots(figsize=(11, 9))
mask = np.triu(np.ones_like(correlation, dtype=bool), k=1)
sns.heatmap(
    correlation,
    annot=True,
    fmt='.2f',
    cmap='RdBu_r',
    center=0,
    linewidths=0.8,
    square=True,
    mask=mask,
    ax=ax,
    cbar_kws={'shrink': 0.8}
)
ax.set_title('Feature Correlation Heatmap', fontsize=16, fontweight='bold', pad=15)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'correlation_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()

# Print strongest correlations with Churn
churn_corr = correlation['Churned'].drop('Churned').abs().sort_values(ascending=False)
print("   Top correlations with Churned:")
for feat, corr_val in churn_corr.head(5).items():
    direction = "+" if correlation.loc[feat, 'Churned'] > 0 else "-"
    print(f"     {feat}: {direction}{corr_val:.3f}")
print("   ✅ Saved: correlation_heatmap.png")

# ==========================================================
# ANALYSIS 6: Active vs Inactive Members (Grouped Bar)
# ==========================================================
print("\n📊 Analysis 6: Active vs Inactive Members...")

activity_churn = df.groupby(['IsActiveMember', 'Gender'])['Churned'].mean() * 100
activity_churn = activity_churn.unstack()

fig, ax = plt.subplots(figsize=(9, 6))
x = np.arange(2)
width = 0.3
bars1 = ax.bar(x - width/2, activity_churn['Female'], width, label='Female',
               color=COLORS['danger'], edgecolor='white', alpha=0.85)
bars2 = ax.bar(x + width/2, activity_churn['Male'], width, label='Male',
               color=COLORS['accent'], edgecolor='white', alpha=0.85)
ax.set_xticks(x)
ax.set_xticklabels(['Inactive', 'Active'], fontsize=13)
ax.set_title('Churn Rate: Active vs Inactive Members by Gender', fontsize=15, fontweight='bold')
ax.set_ylabel('Churn Rate (%)', fontsize=13)
ax.legend(fontsize=12)

for bars in [bars1, bars2]:
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{bar.get_height():.1f}%', ha='center', fontsize=11, fontweight='bold')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'active_vs_inactive.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ Saved: active_vs_inactive.png")

# ==========================================================
# ANALYSIS 7: Products Held vs Churn (Bar Chart)
# ==========================================================
print("\n📊 Analysis 7: Number of Products vs Churn...")

prod_churn = df.groupby('NumOfProducts')['Churned'].agg(['mean', 'count'])
prod_churn.columns = ['ChurnRate', 'Count']
prod_churn['ChurnRate'] *= 100

fig, ax = plt.subplots(figsize=(9, 6))
bar_colors = [COLORS['success'] if v < 20 else COLORS['warning'] if v < 40 else COLORS['danger']
              for v in prod_churn['ChurnRate']]
bars = ax.bar(prod_churn.index.astype(str), prod_churn['ChurnRate'], color=bar_colors,
              edgecolor='white', linewidth=1.5, width=0.5)
ax.set_title('Churn Rate by Number of Products', fontsize=16, fontweight='bold')
ax.set_xlabel('Number of Products', fontsize=13)
ax.set_ylabel('Churn Rate (%)', fontsize=13)

for bar, val, count in zip(bars, prod_churn['ChurnRate'], prod_churn['Count']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
            f'{val:.1f}%\n(n={count:,})', ha='center', fontsize=11, fontweight='bold')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'products_vs_churn.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ Saved: products_vs_churn.png")

# ==========================================================
# ANALYSIS 8: Balance Category vs Churn
# ==========================================================
print("\n📊 Analysis 8: Balance Category vs Churn...")

bal_churn = df.groupby('BalanceCategory')['Churned'].mean() * 100

fig, ax = plt.subplots(figsize=(10, 6))
bar_colors = [COLORS['danger'] if v > 25 else COLORS['accent'] for v in bal_churn.values]
bars = ax.bar(bal_churn.index.astype(str), bal_churn.values, color=bar_colors,
              edgecolor='white', linewidth=1.5, width=0.6)
ax.set_title('Churn Rate by Balance Category', fontsize=16, fontweight='bold')
ax.set_xlabel('Balance Category', fontsize=13)
ax.set_ylabel('Churn Rate (%)', fontsize=13)

for bar, val in zip(bars, bal_churn.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            f'{val:.1f}%', ha='center', fontsize=12, fontweight='bold')

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'balance_vs_churn.png'), dpi=150, bbox_inches='tight')
plt.close()
print("   ✅ Saved: balance_vs_churn.png")

# ==========================================================
# SUMMARY
# ==========================================================
print("\n" + "=" * 60)
print("  EDA COMPLETE — ALL CHARTS SAVED TO reports/")
print("=" * 60)
charts = [f for f in os.listdir(REPORTS_DIR) if f.endswith('.png')]
for c in sorted(charts):
    print(f"   📈 {c}")
print(f"\n   Total: {len(charts)} visualizations generated")
print("✅ Phase 3 Complete!")
