
# ==========================================
# 1. IMPORTS
# ==========================================

import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📊",
    layout="wide"
)

required_columns = [
    "order_id",
    "date",
    "product",
    "branch",
    "quantity",
    "price"
]


# ==========================================
# 3. FUNCTION DEFINITIONS
# ==========================================

# Load data
def load_data(uploaded_file):
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_csv("sales.csv")

    return df


# Clean data
def clean_data(df):
    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    df["date"] = pd.to_datetime(
        df["date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    df = df.dropna(subset=required_columns)

    df = df.drop_duplicates()

    df = df[
        (df["quantity"] > 0) &
        (df["price"] > 0)
    ]

    return df


# Filter data
def filter_data(df):

    branches = ["All"] + df["branch"].unique().tolist()

    selected_branch = st.sidebar.selectbox(
        "Select Branch",
        branches
    )

    if selected_branch != "All":
        df = df[df["branch"] == selected_branch]

    products = ["All"] + df["product"].unique().tolist()

    selected_product = st.sidebar.selectbox(
        "Select Product",
        products
    )

    if selected_product != "All":
        df = df[df["product"] == selected_product]

    return df


# Calculate KPIs
def calculate_kpis(df):

    total_revenue = df["revenue"].sum()
    total_order = df["order_id"].count()
    total_units = df["quantity"].sum()

    lowest_order_value = df["revenue"].min()
    highest_order_value = df["revenue"].max()

    average_order_value = total_revenue / total_order

    return (
        total_revenue,
        total_order,
        total_units,
        lowest_order_value,
        highest_order_value,
        average_order_value
    )


# Create charts
def create_charts(
    sorting_revenue,
    branch_revenue,
    daily_revenue
):

    fig = px.bar(
        x=sorting_revenue.index,
        y=sorting_revenue.values,
        title="Revenue by Product",
        labels={
            "x": "Product",
            "y": "Revenue (EGP)"
        },
        template="plotly_dark"
    )

    fig2 = px.pie(
        names=branch_revenue.index,
        values=branch_revenue.values,
        title="Revenue by Branch",
        labels={
            "names": "Branch",
            "values": "Revenue (EGP)"
        },
        template="plotly_dark"
    )

    fig3 = px.line(
        x=daily_revenue.index,
        y=daily_revenue.values,
        title="Daily Sales Revenue",
        labels={
            "x": "Date",
            "y": "Revenue (EGP)"
        },
        template="plotly_dark",
        markers=True
    )

    return fig, fig2, fig3


# ==========================================
# 4. UPLOAD AND LOAD DATA
# ==========================================

st.title("📊 Sales Analytics Dashboard")

uploaded_file = st.file_uploader(
    "Upload Sales File",
    type=["csv"]
)

try:
    df = load_data(uploaded_file)

except Exception as e:
    st.error(f"Error reading file: {e}")
    st.stop()


# ==========================================
# 5. VALIDATE DATA
# ==========================================

if not all(
    col in df.columns for col in required_columns
):
    st.error(
        "Invalid CSV file. Required columns are missing."
    )
    st.stop()


# ==========================================
# 6. CLEAN AND FILTER DATA
# ==========================================

df = clean_data(df)

df = filter_data(df)

if df.empty:
    st.warning("No sales data available.")
    st.stop()

df = df.copy()


# ==========================================
# 7. CALCULATE REVENUE AND KPIs
# ==========================================

df["revenue"] = df["quantity"] * df["price"]

(
    total_revenue,
    total_order,
    total_units,
    lowest_order_value,
    highest_order_value,
    average_order_value
) = calculate_kpis(df)


# ==========================================
# 8. SALES ANALYSIS
# ==========================================

product_revenue = df.groupby("product")["revenue"].sum()

branch_revenue = df.groupby("branch")["revenue"].sum()

daily_revenue = df.groupby("date")["revenue"].sum()

sorting_revenue = product_revenue.sort_values(
    ascending=False
)

best_product = product_revenue.idxmax()

best_product_revenue = product_revenue.max()

best_branch = branch_revenue.idxmax()

best_branch_revenue = branch_revenue.max()


# ==========================================
# 9. CREATE CHARTS
# ==========================================

fig, fig2, fig3 = create_charts(
    sorting_revenue,
    branch_revenue,
    daily_revenue
)


# ==========================================
# 10. DISPLAY MAIN KPIs
# ==========================================

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Revenue",
    f"{total_revenue:,.2f} EGP"
)

col2.metric(
    "Total Orders",
    f"{total_order}"
)

col3.metric(
    "Total Units Sold",
    f"{total_units:,.0f}"
)


# ==========================================
# 11. DISPLAY ADVANCED KPIs
# ==========================================

col4, col5, col6 = st.columns(3)

col4.metric(
    "Average Order Value",
    f"{average_order_value:,.2f} EGP"
)

col5.metric(
    "Lowest Order Value",
    f"{lowest_order_value:,.2f} EGP"
)

col6.metric(
    "Highest Order Value",
    f"{highest_order_value:,.2f} EGP"
)


# ==========================================
# 12. DISPLAY TOP PERFORMANCE
# ==========================================

col7, col8 = st.columns(2)

col7.metric(
    "Best Product",
    best_product
)

col7.write(
    f"Revenue: {best_product_revenue:,.2f} EGP"
)

col8.metric(
    "Best Branch",
    best_branch
)

col8.write(
    f"Revenue: {best_branch_revenue:,.2f} EGP"
)


# ==========================================
# 13. DISPLAY CHARTS
# ==========================================

st.subheader("Sales Analysis")

chart1, chart2 = st.columns(2)

chart1.plotly_chart(fig)

chart2.plotly_chart(fig2)

st.plotly_chart(fig3)


# ==========================================
# 14. DISPLAY SALES DATA
# ==========================================

st.subheader("Sales Data")

st.dataframe(df)


# ==========================================
# 15. DOWNLOAD CSV REPORT
# ==========================================

csv_data = df.to_csv(index=False)

st.download_button(
    label="Download Sales Report",
    data=csv_data,
    file_name="sales_report.csv",
    mime="text/csv"
)
