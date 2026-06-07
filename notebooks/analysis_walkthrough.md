# 📊 Data Cleaning & Visualization — Analysis Walkthrough

## Overview
This notebook documents the end-to-end data pipeline for cleaning and visualizing
two real-world-style datasets: **Sales Orders** and **Customer Profiles**.

---

## 1. Raw Data Issues Found

### sales_raw.csv
| Issue | Details |
|---|---|
| Missing values | `customer_name` (1), `email` (2), `rating` (2) |
| Duplicate rows | 1 exact duplicate (order_id 1001) |
| Negative age | order_id 1010 had age = -5 |
| Quantity outlier | order_id 1024 had quantity = 999 (data entry error) |

### customers_raw.csv
| Issue | Details |
|---|---|
| Missing values | `email` (1), `phone` (1) |
| Duplicate rows | 1 exact duplicate (C001) |
| Age outlier | C010 had age = 999 |

---

## 2. Cleaning Steps Applied

```python
# Step 1 — Remove duplicates
df = df.drop_duplicates()

# Step 2 — Fill missing values
df['customer_name'] = df['customer_name'].fillna('Unknown Customer')
df['email']         = df['email'].fillna('no-email@unknown.com')
df['rating']        = df['rating'].fillna(df['rating'].median())

# Step 3 — Fix outliers
df.loc[df['age'] < 0, 'age'] = np.nan
df['age'] = df['age'].fillna(df['age'].median())

# Step 4 — Cap quantity outliers at 99th percentile
q99 = df['quantity'].quantile(0.99)
df.loc[df['quantity'] > q99, 'quantity'] = df['quantity'].median()

# Step 5 — Feature engineering
df['order_month']   = df['order_date'].dt.month
df['order_quarter'] = df['order_date'].dt.quarter
```

---

## 3. Key Insights

### Sales
- **Total Revenue**: $16,114.41 across 40 orders
- **Top Category**: Electronics (68.6% of revenue)
- **Top Country**: USA ($5,939.77)
- **Avg Rating**: 4.28 / 5.0
- **Most Used Payment**: Credit Card

### Customers
- **25 unique customers** across 5 countries
- **Avg Annual Spend**: $3,032.80
- **Loyalty Distribution**: 48% Silver, 28% Bronze, 16% Gold, 8% Platinum

---

## 4. Visualizations Generated

| File | Description |
|---|---|
| `dashboard.png` | 5-panel sales dashboard |
| `ratings_analysis.png` | Rating distribution & boxplot by category |
| `customer_loyalty.png` | Loyalty tier bar + scatter plot |
| `correlation_heatmap.png` | Feature correlation matrix |

---

## 5. How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run everything at once
python scripts/run_all.py

# Or run individually
python scripts/01_data_cleaning.py
python scripts/02_visualization.py
python scripts/03_report.py
```
