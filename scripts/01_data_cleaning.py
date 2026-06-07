"""
Script 1: Data Cleaning
- Handles missing values
- Removes duplicates
- Fixes outliers
- Standardizes formats
"""

import pandas as pd
import numpy as np
import os

RAW_DIR  = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
PROC_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
os.makedirs(PROC_DIR, exist_ok=True)

# ══════════════════════════════════════════════════════════════════════════════
# 1. SALES DATASET
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("CLEANING: sales_raw.csv")
print("=" * 60)

sales = pd.read_csv(os.path.join(RAW_DIR, 'sales_raw.csv'))
print(f"\n[RAW] Shape: {sales.shape}")
print(f"[RAW] Missing values:\n{sales.isnull().sum()[sales.isnull().sum() > 0]}")
print(f"[RAW] Duplicate rows: {sales.duplicated().sum()}")

sales = sales.drop_duplicates()
print(f"\n[STEP 1] After removing duplicates: {sales.shape}")

sales['customer_name'] = sales['customer_name'].fillna('Unknown Customer')
sales['email']         = sales['email'].fillna('no-email@unknown.com')

median_rating = sales['rating'].median()
sales['rating'] = sales['rating'].fillna(median_rating)
print(f"[STEP 2] Filled missing ratings with median: {median_rating}")

sales.loc[sales['age'] < 0, 'age'] = np.nan
sales['age'] = sales['age'].fillna(sales['age'].median())
print("[STEP 3] Fixed negative age values")

q99 = sales['quantity'].quantile(0.99)
sales.loc[sales['quantity'] > q99, 'quantity'] = int(sales['quantity'].median())
print(f"[STEP 4] Capped quantity outliers (threshold: {q99:.1f})")

sales['total_price']    = sales['quantity'] * sales['unit_price']
sales['order_date']     = pd.to_datetime(sales['order_date'])
sales['order_month']    = sales['order_date'].dt.month
sales['order_quarter']  = sales['order_date'].dt.quarter

for col in ['customer_name','country','product','category','payment_method']:
    sales[col] = sales[col].str.strip().str.title()

print(f"\n[CLEAN] Shape: {sales.shape}")
print(f"[CLEAN] Missing values: {sales.isnull().sum().sum()}")
sales.to_csv(os.path.join(PROC_DIR, 'sales_clean.csv'), index=False)
print("[SAVED] data/processed/sales_clean.csv")

# ══════════════════════════════════════════════════════════════════════════════
# 2. CUSTOMERS DATASET
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 60)
print("CLEANING: customers_raw.csv")
print("=" * 60)

cust = pd.read_csv(os.path.join(RAW_DIR, 'customers_raw.csv'))
print(f"\n[RAW] Shape: {cust.shape}")
print(f"[RAW] Missing values:\n{cust.isnull().sum()[cust.isnull().sum() > 0]}")
print(f"[RAW] Duplicate rows: {cust.duplicated().sum()}")

cust = cust.drop_duplicates()
cust.loc[cust['age'] > 100, 'age'] = np.nan
cust['age']   = cust['age'].fillna(cust['age'].median())
cust['email'] = cust['email'].fillna('no-email@unknown.com')
cust['phone'] = cust['phone'].fillna('N/A')

cust['signup_date']       = pd.to_datetime(cust['signup_date'])
cust['years_as_customer'] = (pd.Timestamp('2024-12-31') - cust['signup_date']).dt.days // 365

def loyalty_tier(pts):
    if pts >= 5000: return 'Platinum'
    elif pts >= 2000: return 'Gold'
    elif pts >= 500:  return 'Silver'
    else:             return 'Bronze'

cust['loyalty_tier'] = cust['loyalty_points'].apply(loyalty_tier)

print(f"\n[CLEAN] Shape: {cust.shape}")
print(f"[CLEAN] Missing values: {cust.isnull().sum().sum()}")
cust.to_csv(os.path.join(PROC_DIR, 'customers_clean.csv'), index=False)
print("[SAVED] data/processed/customers_clean.csv")

print("\n✅  Data cleaning complete!")
