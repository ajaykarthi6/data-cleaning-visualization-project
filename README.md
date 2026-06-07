# 📊 Data Cleaning & Visualization Project

> Clean, process, and visualize insights from raw datasets using Python.

## Project Structure

```
data_cleaning_project/
├── data/
│   ├── raw/                    # Original unprocessed datasets
│   │   ├── sales_raw.csv       # 41 rows — missing values, duplicates, outliers
│   │   └── customers_raw.csv   # 26 rows — missing values, age outliers
│   └── processed/              # Cleaned, analysis-ready datasets
│       ├── sales_clean.csv
│       └── customers_clean.csv
├── scripts/
│   ├── 01_data_cleaning.py     # Handle missing values, duplicates, outliers
│   ├── 02_visualization.py     # Generate all charts and dashboard
│   ├── 03_report.py            # Generate summary report
│   └── run_all.py              # Run the full pipeline
├── notebooks/
│   └── analysis_walkthrough.md # Step-by-step documentation
├── visualizations/             # Output PNG charts
├── reports/                    # Generated text reports
├── requirements.txt
└── README.md
```

## Key Features

- ✅ **Missing Value Handling** — Median imputation, default fills
- ✅ **Duplicate Removal** — Exact duplicate detection and removal
- ✅ **Outlier Detection** — IQR / percentile-based capping
- ✅ **Feature Engineering** — Loyalty tiers, order month/quarter
- ✅ **Visualizations** — Dashboard, heatmap, loyalty analysis, ratings
- ✅ **Summary Report** — Automated business-level insights

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/ajaykarthi6/data-cleaning-visualization-project.git
cd data-cleaning-visualization-project

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline
python scripts/run_all.py
```

## Libraries Used

| Library | Purpose |
|---|---|
| `pandas` | Data loading, cleaning, transformation |
| `numpy` | Numerical operations, outlier handling |
| `matplotlib` | Core plotting and dashboards |
| `seaborn` | Statistical visualizations |
| `scikit-learn` | Preprocessing utilities |

## Datasets

### sales_raw.csv
40 e-commerce orders across 5 countries with intentional data quality issues.

### customers_raw.csv
25 customer profiles with loyalty points, spend data, and contact info.

## Visualizations

| Chart | Insight |
|---|---|
| Monthly Revenue Trend | Revenue peaks in March 2024 |
| Category Revenue Pie | Electronics = 69% of revenue |
| Top Products | TV and Laptop lead revenue |
| Payment Methods | Credit Card most popular |
| Customer Loyalty | 48% Silver tier customers |
| Correlation Heatmap | Strong unit_price ↔ total_price correlation |

---
*Built as part of a Data Cleaning & Visualization portfolio project.*
