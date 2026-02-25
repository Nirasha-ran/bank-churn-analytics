"""
Generate Executive Summary — Key Findings Visual
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(BASE_DIR, 'reports')

fig, ax = plt.subplots(figsize=(14, 10))
fig.patch.set_facecolor('#0A1628')
ax.set_facecolor('#0A1628')
ax.axis('off')

# Title
ax.text(0.5, 0.95, '🏦 BANK CUSTOMER CHURN ANALYTICS', fontsize=22, fontweight='bold',
        color='white', ha='center', va='top', transform=ax.transAxes)
ax.text(0.5, 0.90, 'Executive Summary — Key Findings', fontsize=14,
        color='#90CAF9', ha='center', va='top', transform=ax.transAxes)

# KPI Cards
kpi_data = [
    ('10,000', 'Total Customers', '#1976D2'),
    ('2,370', 'Churned', '#D32F2F'),
    ('23.7%', 'Churn Rate', '#F57C00'),
    ('$91M+', 'Balance at Risk', '#7B1FA2'),
]

for i, (value, label, color) in enumerate(kpi_data):
    x = 0.125 + i * 0.25
    rect = mpatches.FancyBboxPatch((x - 0.09, 0.73), 0.18, 0.12,
                                    boxstyle="round,pad=0.01",
                                    facecolor=color, alpha=0.25,
                                    edgecolor=color, linewidth=2,
                                    transform=ax.transAxes)
    ax.add_patch(rect)
    ax.text(x, 0.81, value, fontsize=20, fontweight='bold', color='white',
            ha='center', va='center', transform=ax.transAxes)
    ax.text(x, 0.75, label, fontsize=10, color='#B0BEC5',
            ha='center', va='center', transform=ax.transAxes)

# Key Findings
findings = [
    ('🌍', 'GEOGRAPHY', 'Germany has 2× higher churn (~33%) than France & Spain (~17-20%)', '#D32F2F'),
    ('👤', 'AGE GROUP', 'Customers aged 41-60 churn at 32-33% — nearly double younger groups', '#F57C00'),
    ('📱', 'ACTIVITY', 'Inactive members: 26.4% churn vs Active: 21.1%', '#1976D2'),
    ('📦', 'PRODUCTS', 'Customers with 3+ products churn at extremely high rates', '#7B1FA2'),
    ('💡', 'CREDIT SCORE', 'Minimal direct impact on churn — not a standalone predictor', '#388E3C'),
]

y_start = 0.62
for i, (icon, title, desc, color) in enumerate(findings):
    y = y_start - i * 0.09
    ax.text(0.08, y, icon, fontsize=16, ha='center', va='center', transform=ax.transAxes)
    ax.text(0.15, y + 0.015, title, fontsize=11, fontweight='bold', color=color,
            ha='left', va='center', transform=ax.transAxes)
    ax.text(0.15, y - 0.015, desc, fontsize=9, color='#E0E0E0',
            ha='left', va='center', transform=ax.transAxes)

# Recommendations Box
rect = mpatches.FancyBboxPatch((0.05, 0.05), 0.90, 0.17,
                                boxstyle="round,pad=0.01",
                                facecolor='#1B2838', alpha=0.8,
                                edgecolor='#388E3C', linewidth=2,
                                transform=ax.transAxes)
ax.add_patch(rect)

ax.text(0.5, 0.19, '💡 STRATEGIC RECOMMENDATIONS', fontsize=12, fontweight='bold',
        color='#66BB6A', ha='center', va='center', transform=ax.transAxes)

recs = [
    '1. Launch targeted retention campaign in Germany  •  ',
    '2. Assign relationship managers for 40+ customers  •  ',
    '3. Re-engage inactive accounts with email campaigns  •  ',
    '4. Audit product bundling strategy for 3+ product holders'
]
ax.text(0.5, 0.12, '  '.join(recs[:2]), fontsize=8.5, color='#B0BEC5',
        ha='center', va='center', transform=ax.transAxes)
ax.text(0.5, 0.08, '  '.join(recs[2:]), fontsize=8.5, color='#B0BEC5',
        ha='center', va='center', transform=ax.transAxes)

fig.tight_layout()
fig.savefig(os.path.join(REPORTS_DIR, 'key_findings.png'), dpi=200, bbox_inches='tight',
            facecolor='#0A1628')
plt.close()
print("✅ Executive summary saved: key_findings.png")
