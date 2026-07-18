# 🛒 CartClean — E-Commerce Sales Data Cleaner

An interactive Streamlit UI wrapped around a Pandas + NumPy data-cleaning pipeline
for a messy e-commerce sales dataset.

## Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## What it does

- Upload your own `ecommerce_sales_data.csv`, or explore instantly with the built-in demo dataset
- Runs the full cleaning pipeline: fixes out-of-range Age/Discount/Rating values,
  parses currency strings in Profit, standardizes mixed date formats, fills
  missing values (median/mean based on skew), and removes duplicate rows
- **Overview** — raw data preview, dtype breakdown, missing-value chart
- **Cleaning Pipeline** — a readable, step-by-step log of every transformation
- **Before vs After** — side-by-side comparison of nulls, row counts, and samples
- **Insights Dashboard** — revenue trends, category sales, regional breakdown,
  satisfaction, and age distribution, all built with Plotly
- **Export** — download the cleaned CSV

## Files

- `app.py` — the full Streamlit app
- `requirements.txt` — dependencies
