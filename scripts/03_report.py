"""
Script 3: Generate Summary Report
"""
import pandas as pd
import os

PROC_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
RPT_DIR  = os.path.join(os.path.dirname(__file__), '..', 'reports')
os.makedirs(RPT_DIR, exist_ok=True)

sales = pd.read_csv(os.path.join(PROC_DIR, 'sales_clean.csv'), parse_dates=['order_date'])
cust  = pd.read_csv(os.path.join(PROC_DIR, 'customers_clean.csv'))

report = f"""
╔══════════════════════════════════════════════════════════╗
║       DATA CLEANING & VISUALIZATION — SUMMARY REPORT    ║
╚══════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 SALES DATASET SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total Orders          : {len(sales)}
Date Range            : {sales['order_date'].min().date()} → {sales['order_date'].max().date()}
Total Revenue         : ${sales['total_price'].sum():,.2f}
Average Order Value   : ${sales['total_price'].mean():,.2f}
Top Country           : {sales.groupby('country')['total_price'].sum().idxmax()}
Top Product           : {sales.groupby('product')['total_price'].sum().idxmax()}
Top Category          : {sales.groupby('category')['total_price'].sum().idxmax()}
Avg Product Rating    : {sales['rating'].mean():.2f} / 5.0
Most Used Payment     : {sales['payment_method'].value_counts().idxmax()}

Revenue by Category:
{sales.groupby('category')['total_price'].sum().to_string()}

Revenue by Country:
{sales.groupby('country')['total_price'].sum().sort_values(ascending=False).to_string()}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 CUSTOMER DATASET SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total Customers       : {len(cust)}
Avg Age               : {cust['age'].mean():.1f} years
Avg Loyalty Points    : {cust['loyalty_points'].mean():,.0f}
Avg Annual Spend      : ${cust['annual_spend'].mean():,.2f}
Top Spender Country   : {cust.groupby('country')['annual_spend'].sum().idxmax()}

Loyalty Tier Breakdown:
{cust['loyalty_tier'].value_counts().to_string()}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 DATA CLEANING STEPS APPLIED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 ✔  Removed duplicate rows
 ✔  Filled missing customer names
 ✔  Filled missing email addresses
 ✔  Imputed missing ratings with median
 ✔  Fixed negative/invalid age values
 ✔  Capped quantity outliers (99th percentile)
 ✔  Recalculated total_price post-fix
 ✔  Parsed and standardized date columns
 ✔  Normalized text casing across columns
 ✔  Added derived columns (order_month, quarter, loyalty_tier)
"""

print(report)
with open(os.path.join(RPT_DIR, 'summary_report.txt'), 'w') as f:
    f.write(report)
print("[SAVED] reports/summary_report.txt")
