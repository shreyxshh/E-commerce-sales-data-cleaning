"""
Reel Clean Style Sibling Project — E-Commerce Sales Data Cleaner
------------------------------------------------------------------
A colorful, interactive Streamlit app that wraps a Pandas/NumPy
data-cleaning pipeline for a messy e-commerce sales dataset.

Author: Shreyash Singh Rawat
"""

import io
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ──────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CartClean | E-Commerce Data Cleaner",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────
# GLOBAL STYLE
# ──────────────────────────────────────────────────────────────────────────
PRIMARY = "#7C3AED"
SECONDARY = "#EC4899"
ACCENT = "#06B6D4"
SUCCESS = "#10B981"
WARNING = "#F59E0B"
DARK_BG = "#0F0B1E"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Inter:wght@400;500;600&display=swap');

    html, body, [class*="css"]  {{
        font-family: 'Inter', sans-serif;
    }}

    .stApp {{
        background: radial-gradient(circle at 10% 0%, #1a1235 0%, {DARK_BG} 45%, #0a0716 100%);
        color: #EDEBFA;
    }}

    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #150F2B 0%, #0B0818 100%);
        border-right: 1px solid rgba(124,58,237,0.25);
    }}

    h1, h2, h3 {{
        font-family: 'Sora', sans-serif !important;
        letter-spacing: -0.5px;
    }}

    /* Hero banner */
    .hero {{
        padding: 34px 40px;
        border-radius: 22px;
        background: linear-gradient(120deg, rgba(124,58,237,0.35), rgba(236,72,153,0.28), rgba(6,182,212,0.25));
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 20px 60px -20px rgba(124,58,237,0.55);
        margin-bottom: 26px;
    }}
    .hero h1 {{
        font-size: 2.4rem;
        margin: 0 0 6px 0;
        background: linear-gradient(90deg, #ffffff, #c9b8ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .hero p {{
        font-size: 1.02rem;
        color: #C9C3E8;
        margin: 0;
    }}
    .badge {{
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.4px;
        margin-right: 8px;
        margin-top: 14px;
    }}

    /* Metric cards */
    .metric-card {{
        border-radius: 16px;
        padding: 18px 20px;
        background: rgba(255,255,255,0.045);
        border: 1px solid rgba(255,255,255,0.08);
        transition: all .25s ease;
    }}
    .metric-card:hover {{
        transform: translateY(-3px);
        border-color: rgba(124,58,237,0.5);
        box-shadow: 0 10px 30px -10px rgba(124,58,237,0.5);
    }}
    .metric-label {{
        font-size: 0.78rem;
        color: #9C93C7;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin-bottom: 6px;
    }}
    .metric-value {{
        font-size: 1.7rem;
        font-weight: 700;
        font-family: 'Sora', sans-serif;
    }}
    .metric-sub {{
        font-size: 0.78rem;
        margin-top: 4px;
    }}

    /* Section card */
    .card {{
        border-radius: 18px;
        padding: 24px 26px;
        background: rgba(255,255,255,0.035);
        border: 1px solid rgba(255,255,255,0.07);
        margin-bottom: 20px;
    }}

    .step-pill {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 14px;
        border-radius: 999px;
        background: rgba(124,58,237,0.18);
        border: 1px solid rgba(124,58,237,0.4);
        color: #D8C9FF;
        font-size: 0.82rem;
        font-weight: 600;
        margin: 4px 6px 4px 0;
    }}

    div[data-testid="stMetricValue"] {{
        font-family: 'Sora', sans-serif;
    }}

    .stButton>button, .stDownloadButton>button {{
        background: linear-gradient(90deg, {PRIMARY}, {SECONDARY});
        color: white;
        border: none;
        border-radius: 12px;
        padding: 10px 22px;
        font-weight: 600;
        transition: all .2s ease;
    }}
    .stButton>button:hover, .stDownloadButton>button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 10px 25px -8px rgba(236,72,153,0.6);
    }}

    footer {{visibility: hidden;}}
    #MainMenu {{visibility: hidden;}}
    </style>
    """,
    unsafe_allow_html=True,
)


def metric_card(label, value, sub="", color=SUCCESS, col=None):
    target = col if col is not None else st
    target.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-sub" style="color:{color}">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


PLOTLY_TEMPLATE = "plotly_dark"
COLOR_SEQ = [PRIMARY, SECONDARY, ACCENT, SUCCESS, WARNING, "#F472B6", "#818CF8", "#34D399"]


def style_fig(fig, title=None, height=420):
    fig.update_layout(
        template=PLOTLY_TEMPLATE,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color="#EDEBFA"),
        title=dict(text=title, font=dict(family="Sora, sans-serif", size=18)) if title else None,
        height=height,
        margin=dict(l=10, r=10, t=60 if title else 20, b=10),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    return fig


# ──────────────────────────────────────────────────────────────────────────
# CLEANING PIPELINE (mirrors the notebook logic exactly)
# ──────────────────────────────────────────────────────────────────────────
def clean_age(age):
    if pd.isnull(age):
        return np.nan
    if age < 0 or age > 100:
        return np.nan
    return age


def clean_city(city):
    if pd.isnull(city):
        return np.nan
    return city


def clean_discount(discount):
    if pd.isnull(discount):
        return np.nan
    if discount > 100 or discount < 0:
        return np.nan
    return discount


def clean_rating(rating):
    if pd.isnull(rating):
        return np.nan
    if rating > 10 or rating < 0:
        return np.nan
    return rating


def clean_profit(profit):
    if pd.isnull(profit):
        return np.nan
    if isinstance(profit, str):
        profit = profit.lstrip("$₹")
        try:
            profit = float(profit)
        except ValueError:
            return np.nan
    if profit < 0:
        return np.nan
    return profit


def clean_price(price):
    if pd.isnull(price):
        return np.nan
    if isinstance(price, str):
        price = price.replace(",", "")
    try:
        return float(price)
    except ValueError:
        return np.nan


def run_cleaning_pipeline(raw_df: pd.DataFrame):
    """Runs the full cleaning pipeline, returns cleaned df + a log of steps."""
    df = raw_df.copy()
    log = []

    def snap(step, detail):
        log.append({"step": step, "detail": detail})

    nulls_before = int(df.isnull().sum().sum())
    dupes_before = int(df.duplicated().sum())
    rows_before = len(df)

    # 1. Age
    if "Age" in df.columns:
        before_na = df["Age"].isnull().sum()
        df["Age"] = df["Age"].apply(clean_age)
        out_of_range = df["Age"].isnull().sum() - before_na
        df["Age"] = df["Age"].fillna(df["Age"].median())
        snap("Age", f"Fixed {int(out_of_range)} out-of-range values, filled nulls with median ({df['Age'].median():.1f})")

    # 2. City
    if "City" in df.columns:
        missing_city = df["City"].isnull().sum()
        df["City"] = df["City"].apply(clean_city)
        df["City"] = df["City"].fillna("Unknown")
        snap("City", f"Filled {int(missing_city)} missing values with 'Unknown'")

    # 3. Delivery_Date
    if "Delivery_Date" in df.columns:
        df["Delivery_Date"] = pd.to_datetime(df["Delivery_Date"], format="mixed", errors="coerce")
        missing_dd = df["Delivery_Date"].isnull().sum()
        df["Delivery_Date"] = df["Delivery_Date"].fillna(df["Delivery_Date"].mean())
        snap("Delivery_Date", f"Standardized date formats, filled {int(missing_dd)} nulls with mean date")

    # 4. Discount
    if "Discount" in df.columns:
        before_na = df["Discount"].isnull().sum()
        df["Discount"] = df["Discount"].apply(clean_discount)
        out_of_range = df["Discount"].isnull().sum() - before_na
        df["Discount"] = df["Discount"].fillna(df["Discount"].mean())
        snap("Discount", f"Removed {int(out_of_range)} outliers (>100% or <0%), filled nulls with mean")

    # 5. Rating
    if "Rating" in df.columns:
        before_na = df["Rating"].isnull().sum()
        df["Rating"] = df["Rating"].apply(clean_rating)
        out_of_range = df["Rating"].isnull().sum() - before_na
        df["Rating"] = df["Rating"].fillna(df["Rating"].mean())
        snap("Rating", f"Removed {int(out_of_range)} invalid ratings, filled nulls with mean")

    # 6. Customer_Satisfaction
    if "Customer_Satisfaction" in df.columns:
        missing_cs = df["Customer_Satisfaction"].isnull().sum()
        df["Customer_Satisfaction"] = df["Customer_Satisfaction"].fillna("Unknown")
        snap("Customer_Satisfaction", f"Filled {int(missing_cs)} missing values with 'Unknown'")

    # 7. Profit
    if "Profit" in df.columns:
        before_na = df["Profit"].isnull().sum()
        df["Profit"] = df["Profit"].apply(clean_profit)
        currency_fixed = df["Profit"].notnull().sum()
        df["Profit"] = df["Profit"].fillna(df["Profit"].median())
        snap("Profit", f"Stripped currency symbols ($/₹) and converted to float, filled nulls with median")

    # 8. Duplicates
    dupes_removed = int(df.duplicated().sum())
    df.drop_duplicates(inplace=True)
    snap("Duplicates", f"Removed {dupes_removed} duplicate rows")

    # 9. Order_Date
    if "Order_Date" in df.columns:
        df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed", errors="coerce")
        snap("Order_Date", "Converted to proper datetime format")

    # 10. Unit_Price
    if "Unit_Price" in df.columns:
        df["Unit_Price"] = df["Unit_Price"].apply(clean_price)
        snap("Unit_Price", "Stripped commas and converted to float")

    nulls_after = int(df.isnull().sum().sum())
    rows_after = len(df)

    summary = {
        "rows_before": rows_before,
        "rows_after": rows_after,
        "nulls_before": nulls_before,
        "nulls_after": nulls_after,
        "dupes_before": dupes_before,
        "dupes_removed": dupes_removed,
    }
    return df, log, summary


@st.cache_data(show_spinner=False)
def load_csv(file_bytes):
    return pd.read_csv(io.BytesIO(file_bytes))


def make_demo_data(n=1200, seed=42):
    """Generate a synthetic messy e-commerce dataset matching the notebook's schema,
    for people exploring the app without their own file."""
    rng = np.random.default_rng(seed)
    cities = ["Bhopal", "Mumbai", "Delhi", "Bengaluru", "Pune", "Chennai", np.nan]
    states = ["Madhya Pradesh", "Maharashtra", "Delhi", "Karnataka", "Tamil Nadu"]
    cats = ["Electronics", "Fashion", "Home", "Beauty", "Sports", "Books"]
    membership = ["Silver", "Gold", "Platinum", "Bronze"]
    payment = ["UPI", "Credit Card", "Debit Card", "COD", "Wallet"]
    status = ["Delivered", "Cancelled", "Returned", "Processing"]
    satisfaction = ["Happy", "Neutral", "Unhappy", np.nan]
    regions = ["East", "West", "North", "South"]
    warehouses = ["WH-North", "WH-South", "WH-East", "WH-West"]

    n_rows = n
    df = pd.DataFrame({
        "Row_ID": np.arange(1, n_rows + 1),
        "Customer_ID": [f"CUST{i:05d}" for i in rng.integers(1, 2000, n_rows)],
        "Customer_Name": rng.choice(["Karan Mehta", "Isha Patel", "Aman Gupta", "Riya Shah", "Vikram Rao"], n_rows),
        "Gender": rng.choice(["Male", "Female"], n_rows),
        "Age": rng.choice(list(rng.integers(18, 70, 40)) + [np.nan, -5, 150], n_rows),
        "City": rng.choice(cities, n_rows),
        "State": rng.choice(states, n_rows),
        "Country": "India",
        "Membership_Type": rng.choice(membership, n_rows),
        "Order_ID": [f"ORD{i:06d}" for i in rng.integers(100000, 999999, n_rows)],
        "Order_Date": rng.choice(pd.date_range("2023-01-01", "2024-12-31").astype(str), n_rows),
        "Delivery_Date": rng.choice(list(pd.date_range("2023-01-05", "2025-01-10").astype(str)) + [None] * 20, n_rows),
        "Payment_Method": rng.choice(payment, n_rows),
        "Order_Status": rng.choice(status, n_rows),
        "Product_Category": rng.choice(cats, n_rows),
        "Product_Name": rng.choice(["Wireless Mouse", "Sneakers", "Blender", "Face Cream", "Yoga Mat", "Novel"], n_rows),
        "Quantity": rng.integers(1, 6, n_rows),
        "Unit_Price": [f"{v:,.2f}" for v in rng.uniform(200, 20000, n_rows)],
        "Discount": rng.choice(list(rng.uniform(0, 60, 40)) + [np.nan, -10, 150], n_rows),
        "Shipping_Cost": rng.uniform(20, 500, n_rows).round(2),
        "Tax": rng.uniform(10, 300, n_rows).round(2),
        "Total_Amount": rng.uniform(300, 25000, n_rows).round(2),
        "Website_Visits": rng.integers(1, 20, n_rows),
        "Time_On_Website": rng.uniform(0.5, 15, n_rows).round(1),
        "Rating": rng.choice(list(rng.integers(1, 6, 5).astype(float)) + [np.nan, 15, -2], n_rows),
        "Returned_Product": rng.choice(["Yes", "No"], n_rows),
        "Customer_Satisfaction": rng.choice(satisfaction, n_rows),
        "Salesperson": [f"Agent_{i}" for i in rng.integers(1, 30, n_rows)],
        "Region": rng.choice(regions, n_rows),
        "Warehouse": rng.choice(warehouses, n_rows),
        "Profit": [
            (rng.choice(["$", "₹", ""]) + f"{v:.2f}") if rng.random() > 0.05 else None
            for v in rng.normal(500, 300, n_rows)
        ],
        "Cost": rng.uniform(100, 5000, n_rows).round(2),
        "Revenue": rng.uniform(500, 30000, n_rows).round(2),
    })
    # duplicate some rows on purpose
    dupes = df.sample(int(n_rows * 0.03), random_state=1)
    df = pd.concat([df, dupes], ignore_index=True)
    return df


# ──────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🛒 CartClean")
    st.caption("E-Commerce Data Cleaning Studio")
    st.markdown("---")

    data_source = st.radio(
        "Data source",
        ["Upload my CSV", "Use demo dataset"],
        index=0,
    )

    uploaded_file = None
    if data_source == "Upload my CSV":
        uploaded_file = st.file_uploader("Upload ecommerce_sales_data.csv", type=["csv"])

    st.markdown("---")
    page = st.radio(
        "Navigate",
        ["🏠 Overview", "🧹 Cleaning Pipeline", "⚖️ Before vs After", "📊 Insights Dashboard", "⬇️ Export"],
    )

    st.markdown("---")
    st.markdown(
        """
        <div style="font-size:0.78rem; color:#9C93C7; line-height:1.5;">
        Built with <b>Pandas</b> + <b>NumPy</b> + <b>Streamlit</b><br>
        Handles missing values, outliers,<br>type mismatches & duplicates.
        </div>
        """,
        unsafe_allow_html=True,
    )

# ──────────────────────────────────────────────────────────────────────────
# LOAD DATA
# ──────────────────────────────────────────────────────────────────────────
raw_df = None
if data_source == "Use demo dataset":
    raw_df = make_demo_data()
elif uploaded_file is not None:
    raw_df = load_csv(uploaded_file.getvalue())

# ──────────────────────────────────────────────────────────────────────────
# HERO
# ──────────────────────────────────────────────────────────────────────────
st.markdown(
    f"""
    <div class="hero">
        <h1>🛒 CartClean — E-Commerce Sales Data Cleaner</h1>
        <p>An interactive Pandas &amp; NumPy pipeline that transforms messy, real-world
        e-commerce data into an analysis-ready dataset — missing values, outliers,
        inconsistent types, and duplicates handled automatically.</p>
        <span class="badge" style="background:rgba(124,58,237,0.25); color:#D8C9FF;">Pandas</span>
        <span class="badge" style="background:rgba(6,182,212,0.2); color:#9EEAF9;">NumPy</span>
        <span class="badge" style="background:rgba(236,72,153,0.2); color:#FBB6D9;">Streamlit</span>
        <span class="badge" style="background:rgba(16,185,129,0.2); color:#8CF5C9;">Plotly</span>
    </div>
    """,
    unsafe_allow_html=True,
)

if raw_df is None:
    st.info("👈 Upload your `ecommerce_sales_data.csv` from the sidebar, or switch to **Use demo dataset** to explore the app right away.")
    st.stop()

# Run pipeline once, cache in session
if "cleaned_result" not in st.session_state or st.session_state.get("_raw_shape") != raw_df.shape:
    with st.spinner("Running cleaning pipeline..."):
        cleaned_df, log, summary = run_cleaning_pipeline(raw_df)
    st.session_state["cleaned_result"] = (cleaned_df, log, summary)
    st.session_state["_raw_shape"] = raw_df.shape

cleaned_df, log, summary = st.session_state["cleaned_result"]

# ──────────────────────────────────────────────────────────────────────────
# PAGE: OVERVIEW
# ──────────────────────────────────────────────────────────────────────────
if page == "🏠 Overview":
    c1, c2, c3, c4 = st.columns(4)
    metric_card("Total Rows", f"{summary['rows_before']:,}", "raw dataset", ACCENT, c1)
    metric_card("Duplicates Removed", f"{summary['dupes_removed']:,}", "now unique rows", WARNING, c2)
    metric_card("Missing Values Fixed", f"{summary['nulls_before'] - summary['nulls_after']:,}", f"{summary['nulls_before']:,} → {summary['nulls_after']:,}", SUCCESS, c3)
    metric_card("Clean Rows", f"{summary['rows_after']:,}", "ready for analysis", PRIMARY, c4)

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1.3, 1])

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📥 Raw Data Preview")
        st.dataframe(raw_df.head(20), use_container_width=True, height=380)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧬 Column Types")
        dtype_counts = raw_df.dtypes.astype(str).value_counts().reset_index()
        dtype_counts.columns = ["Type", "Count"]
        fig = px.pie(dtype_counts, names="Type", values="Count", hole=0.55, color_discrete_sequence=COLOR_SEQ)
        style_fig(fig, height=340)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🕳️ Missing Values by Column (raw)")
    miss = raw_df.isnull().sum()
    miss = miss[miss > 0].sort_values(ascending=False)
    if len(miss):
        fig = px.bar(
            x=miss.values, y=miss.index, orientation="h",
            color=miss.values, color_continuous_scale=[ACCENT, SECONDARY],
            labels={"x": "Missing count", "y": ""},
        )
        style_fig(fig, height=max(300, 34 * len(miss)))
        fig.update_coloraxes(showscale=False)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No missing values detected in this dataset! 🎉")
    st.markdown("</div>", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────
# PAGE: CLEANING PIPELINE
# ──────────────────────────────────────────────────────────────────────────
elif page == "🧹 Cleaning Pipeline":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🧹 Step-by-Step Cleaning Log")
    st.caption("Every transformation applied to the raw dataset, in order.")

    icons = ["🎂", "🏙️", "🚚", "💸", "⭐", "😊", "💰", "🔁", "📅", "🏷️"]
    for i, item in enumerate(log):
        icon = icons[i % len(icons)]
        st.markdown(
            f"""
            <div style="display:flex; gap:16px; align-items:flex-start; padding:14px 4px; border-bottom:1px solid rgba(255,255,255,0.06);">
                <div style="font-size:1.4rem;">{icon}</div>
                <div>
                    <div style="font-weight:700; font-family:'Sora',sans-serif; color:#EDEBFA;">{item['step']}</div>
                    <div style="color:#B7AEE0; font-size:0.9rem;">{item['detail']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🛠️ Techniques Used")
    techniques = [
        "Outlier detection via domain-valid ranges (Age, Discount, Rating)",
        "Skew-aware imputation — median for skewed data, mean for centered data",
        "Currency & thousands-separator string parsing (Profit, Unit_Price)",
        "Mixed-format date parsing with pd.to_datetime(errors='coerce')",
        "Placeholder imputation for categorical text fields",
        "Exact duplicate row detection & removal",
    ]
    for t in techniques:
        st.markdown(f'<span class="step-pill">✅ {t}</span>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────
# PAGE: BEFORE VS AFTER
# ──────────────────────────────────────────────────────────────────────────
elif page == "⚖️ Before vs After":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⚖️ Missing Values — Before vs After")
    before = raw_df.isnull().sum()
    after = cleaned_df.reindex(columns=raw_df.columns).isnull().sum() if set(raw_df.columns).issubset(cleaned_df.columns) else None
    common_cols = [c for c in raw_df.columns if c in cleaned_df.columns]
    before = raw_df[common_cols].isnull().sum()
    after = cleaned_df[common_cols].isnull().sum()
    comp = pd.DataFrame({"Column": common_cols, "Before": before.values, "After": after.values})
    comp = comp[(comp["Before"] > 0) | (comp["After"] > 0)]
    if len(comp):
        fig = go.Figure()
        fig.add_bar(name="Before", x=comp["Column"], y=comp["Before"], marker_color=SECONDARY)
        fig.add_bar(name="After", x=comp["Column"], y=comp["After"], marker_color=SUCCESS)
        fig.update_layout(barmode="group")
        style_fig(fig, height=420)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No missing values in either dataset for comparable columns.")
    st.markdown("</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📦 Row Count")
        fig = go.Figure(go.Bar(
            x=["Raw", "Cleaned"], y=[summary["rows_before"], summary["rows_after"]],
            marker_color=[SECONDARY, SUCCESS], text=[summary["rows_before"], summary["rows_after"]],
            textposition="outside",
        ))
        style_fig(fig, height=340)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🧮 Total Null Cells")
        fig = go.Figure(go.Bar(
            x=["Raw", "Cleaned"], y=[summary["nulls_before"], summary["nulls_after"]],
            marker_color=[SECONDARY, SUCCESS], text=[summary["nulls_before"], summary["nulls_after"]],
            textposition="outside",
        ))
        style_fig(fig, height=340)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🔍 Side-by-Side Sample")
    t1, t2 = st.tabs(["Raw", "Cleaned"])
    with t1:
        st.dataframe(raw_df.head(15), use_container_width=True)
    with t2:
        st.dataframe(cleaned_df.head(15), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────
# PAGE: INSIGHTS DASHBOARD
# ──────────────────────────────────────────────────────────────────────────
elif page == "📊 Insights Dashboard":
    df = cleaned_df

    c1, c2, c3, c4 = st.columns(4)
    if "Revenue" in df.columns:
        metric_card("Total Revenue", f"₹{df['Revenue'].sum():,.0f}", "", ACCENT, c1)
    if "Profit" in df.columns:
        metric_card("Total Profit", f"₹{df['Profit'].sum():,.0f}", "", SUCCESS, c2)
    if "Rating" in df.columns:
        metric_card("Avg Rating", f"{df['Rating'].mean():.2f} ⭐", "out of 5", WARNING, c3)
    if "Customer_ID" in df.columns:
        metric_card("Unique Customers", f"{df['Customer_ID'].nunique():,}", "", PRIMARY, c4)

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        if "Product_Category" in df.columns:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("🛍️ Sales by Category")
            cat_counts = df["Product_Category"].value_counts().reset_index()
            cat_counts.columns = ["Category", "Orders"]
            fig = px.bar(cat_counts, x="Category", y="Orders", color="Category", color_discrete_sequence=COLOR_SEQ)
            style_fig(fig, height=380)
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        if "Region" in df.columns and "Revenue" in df.columns:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("🌍 Revenue by Region")
            rev = df.groupby("Region")["Revenue"].sum().reset_index()
            fig = px.pie(rev, names="Region", values="Revenue", hole=0.5, color_discrete_sequence=COLOR_SEQ)
            style_fig(fig, height=380)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

    c3, c4 = st.columns(2)
    with c3:
        if "Order_Date" in df.columns and "Revenue" in df.columns:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("📈 Revenue Trend Over Time")
            trend = df.dropna(subset=["Order_Date"]).copy()
            trend["Month"] = pd.to_datetime(trend["Order_Date"]).dt.to_period("M").astype(str)
            monthly = trend.groupby("Month")["Revenue"].sum().reset_index()
            fig = px.area(monthly, x="Month", y="Revenue", color_discrete_sequence=[ACCENT])
            style_fig(fig, height=380)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

    with c4:
        if "Customer_Satisfaction" in df.columns:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.subheader("😊 Customer Satisfaction")
            sat = df["Customer_Satisfaction"].value_counts().reset_index()
            sat.columns = ["Satisfaction", "Count"]
            fig = px.bar(sat, x="Satisfaction", y="Count", color="Satisfaction", color_discrete_sequence=COLOR_SEQ)
            style_fig(fig, height=380)
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

    if "Age" in df.columns:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("👥 Age Distribution")
        fig = px.histogram(df, x="Age", nbins=30, color_discrete_sequence=[SECONDARY])
        style_fig(fig, height=360)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────
# PAGE: EXPORT
# ──────────────────────────────────────────────────────────────────────────
elif page == "⬇️ Export":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⬇️ Download Cleaned Dataset")
    st.write("Your cleaned dataset is ready — no missing values, no duplicates, consistent types.")

    c1, c2, c3 = st.columns(3)
    metric_card("Final Rows", f"{summary['rows_after']:,}", "", SUCCESS, c1)
    metric_card("Final Columns", f"{cleaned_df.shape[1]}", "", ACCENT, c2)
    metric_card("Remaining Nulls", f"{summary['nulls_after']}", "", WARNING, c3)

    csv_bytes = cleaned_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download cleaned_ecommerce_data.csv",
        data=csv_bytes,
        file_name="cleaned_ecommerce_data.csv",
        mime="text/csv",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("🧾 Final Data Types")
    dtype_df = cleaned_df.dtypes.astype(str).reset_index()
    dtype_df.columns = ["Column", "Dtype"]
    st.dataframe(dtype_df, use_container_width=True, height=380)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div style="text-align:center; padding:30px 0 10px 0; color:#6B6296; font-size:0.82rem;">
    Built with 🐼 Pandas · 🔢 NumPy · 🎈 Streamlit · 📊 Plotly
    </div>
    """,
    unsafe_allow_html=True,
)
