"""
Script 2: Data Visualization
- Sales trends
- Category breakdown
- Payment methods
- Country distribution
- Customer loyalty tiers
- Correlation heatmap
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import os

# ── Paths ──────────────────────────────────────────────────────────────────────
PROC_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
VIZ_DIR  = os.path.join(os.path.dirname(__file__), '..', 'visualizations')
os.makedirs(VIZ_DIR, exist_ok=True)

sales = pd.read_csv(os.path.join(PROC_DIR, 'sales_clean.csv'), parse_dates=['order_date'])
cust  = pd.read_csv(os.path.join(PROC_DIR, 'customers_clean.csv'))

# Palette
PALETTE = ['#4C72B0','#DD8452','#55A868','#C44E52','#8172B3','#937860']
sns.set_theme(style='whitegrid', palette=PALETTE)

# ══════════════════════════════════════════════════════════════════════════════
# FIG 1 ─ Dashboard (2×3 grid)
# ══════════════════════════════════════════════════════════════════════════════
fig = plt.figure(figsize=(18, 12))
fig.suptitle('Sales Data Cleaning & Visualization Dashboard', fontsize=18, fontweight='bold', y=0.98)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

# --- 1. Monthly Revenue Trend
ax1 = fig.add_subplot(gs[0, :2])
monthly = sales.groupby(sales['order_date'].dt.to_period('M'))['total_price'].sum().reset_index()
monthly['order_date'] = monthly['order_date'].astype(str)
ax1.plot(monthly['order_date'], monthly['total_price'], marker='o', linewidth=2.5,
         color=PALETTE[0], markersize=7)
ax1.fill_between(range(len(monthly)), monthly['total_price'], alpha=0.15, color=PALETTE[0])
ax1.set_xticks(range(len(monthly)))
ax1.set_xticklabels(monthly['order_date'], rotation=30, ha='right')
ax1.set_title('Monthly Revenue Trend', fontweight='bold')
ax1.set_ylabel('Total Revenue ($)')
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

# --- 2. Category Revenue Pie
ax2 = fig.add_subplot(gs[0, 2])
cat_rev = sales.groupby('category')['total_price'].sum()
ax2.pie(cat_rev, labels=cat_rev.index, autopct='%1.1f%%', startangle=140,
        colors=PALETTE[:len(cat_rev)], wedgeprops={'edgecolor':'white','linewidth':1.5})
ax2.set_title('Revenue by Category', fontweight='bold')

# --- 3. Top 10 Products by Revenue
ax3 = fig.add_subplot(gs[1, 0])
top_products = sales.groupby('product')['total_price'].sum().nlargest(10)
bars = ax3.barh(top_products.index, top_products.values, color=PALETTE[2], edgecolor='white')
ax3.set_title('Top 10 Products by Revenue', fontweight='bold')
ax3.set_xlabel('Revenue ($)')
ax3.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for bar, val in zip(bars, top_products.values):
    ax3.text(val + 20, bar.get_y() + bar.get_height()/2,
             f'${val:,.0f}', va='center', fontsize=7)

# --- 4. Payment Method Distribution
ax4 = fig.add_subplot(gs[1, 1])
pay = sales['payment_method'].value_counts()
ax4.bar(pay.index, pay.values, color=PALETTE[:len(pay)], edgecolor='white', linewidth=0.8)
ax4.set_title('Orders by Payment Method', fontweight='bold')
ax4.set_ylabel('Number of Orders')
plt.setp(ax4.get_xticklabels(), rotation=20, ha='right', fontsize=9)

# --- 5. Country Revenue
ax5 = fig.add_subplot(gs[1, 2])
country_rev = sales.groupby('country')['total_price'].sum().sort_values(ascending=True)
ax5.barh(country_rev.index, country_rev.values, color=PALETTE[4], edgecolor='white')
ax5.set_title('Revenue by Country', fontweight='bold')
ax5.set_xlabel('Revenue ($)')
ax5.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

plt.savefig(os.path.join(VIZ_DIR, 'dashboard.png'), dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] visualizations/dashboard.png")

# ══════════════════════════════════════════════════════════════════════════════
# FIG 2 ─ Rating Distribution & Box plots
# ══════════════════════════════════════════════════════════════════════════════
fig2, axes = plt.subplots(1, 2, figsize=(14, 5))
fig2.suptitle('Product Ratings Analysis', fontsize=14, fontweight='bold')

# Rating histogram
sns.histplot(sales['rating'], bins=15, kde=True, ax=axes[0], color=PALETTE[0])
axes[0].set_title('Distribution of Product Ratings')
axes[0].set_xlabel('Rating')
axes[0].axvline(sales['rating'].mean(), color='red', linestyle='--', label=f"Mean: {sales['rating'].mean():.2f}")
axes[0].legend()

# Rating by category boxplot
sns.boxplot(data=sales, x='category', y='rating', ax=axes[1], palette=PALETTE)
axes[1].set_title('Ratings by Category')
axes[1].set_xlabel('Category')
axes[1].set_ylabel('Rating')

plt.tight_layout()
plt.savefig(os.path.join(VIZ_DIR, 'ratings_analysis.png'), dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] visualizations/ratings_analysis.png")

# ══════════════════════════════════════════════════════════════════════════════
# FIG 3 ─ Customer Loyalty Tiers
# ══════════════════════════════════════════════════════════════════════════════
fig3, axes = plt.subplots(1, 2, figsize=(13, 5))
fig3.suptitle('Customer Loyalty Analysis', fontsize=14, fontweight='bold')

tier_order = ['Bronze', 'Silver', 'Gold', 'Platinum']
tier_colors = {'Bronze':'#cd7f32','Silver':'#C0C0C0','Gold':'#FFD700','Platinum':'#E5E4E2'}
tier_cnt = cust['loyalty_tier'].value_counts().reindex(tier_order).dropna()

axes[0].bar(tier_cnt.index, tier_cnt.values,
            color=[tier_colors[t] for t in tier_cnt.index], edgecolor='grey', linewidth=0.8)
axes[0].set_title('Customers per Loyalty Tier')
axes[0].set_ylabel('Number of Customers')
for i, v in enumerate(tier_cnt.values):
    axes[0].text(i, v + 0.1, str(v), ha='center', fontweight='bold')

axes[1].scatter(cust['loyalty_points'], cust['annual_spend'],
                c=[list(tier_colors.values())[tier_order.index(t)]
                   for t in cust['loyalty_tier']], s=80, edgecolors='grey', linewidths=0.5, alpha=0.85)
axes[1].set_title('Loyalty Points vs Annual Spend')
axes[1].set_xlabel('Loyalty Points')
axes[1].set_ylabel('Annual Spend ($)')
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=tier_colors[t], edgecolor='grey', label=t) for t in tier_order]
axes[1].legend(handles=legend_elements)

plt.tight_layout()
plt.savefig(os.path.join(VIZ_DIR, 'customer_loyalty.png'), dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] visualizations/customer_loyalty.png")

# ══════════════════════════════════════════════════════════════════════════════
# FIG 4 ─ Correlation Heatmap
# ══════════════════════════════════════════════════════════════════════════════
fig4, ax = plt.subplots(figsize=(8, 6))
numeric_cols = sales[['age','quantity','unit_price','total_price','rating','order_month','order_quarter']]
corr = numeric_cols.corr()
mask = pd.DataFrame(False, index=corr.index, columns=corr.columns)
import numpy as np
mask_np = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask_np, annot=True, fmt='.2f', cmap='coolwarm',
            center=0, ax=ax, linewidths=0.5, cbar_kws={'shrink':0.8})
ax.set_title('Feature Correlation Heatmap (Sales)', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(VIZ_DIR, 'correlation_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()
print("[SAVED] visualizations/correlation_heatmap.png")

print("\n✅  All visualizations saved!")
