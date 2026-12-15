import os
import streamlit as st
import matplotlib.pyplot as plt

from sql.metrics import (
    get_business_metrics,
    get_top_products,
    get_top_countries,
    get_monthly_revenue
)

from data_pipeline.etl import run_pipeline


st.set_page_config(
    page_title="Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Business Intelligence Dashboard")
st.write("Retail Sales Performance Analytics")

DB_PATH = "retail_business.db"
DATA_FILE = "Online Retail.xlsx"

DATA_URL = (
    "https://archive.ics.uci.edu/static/public/"
    "352/online+retail.zip"
)


# Create database automatically if missing
if not os.path.exists(DB_PATH):

    st.info("Preparing retail database for the first time...")

    if not os.path.exists(DATA_FILE):

        import requests
        import zipfile

        response = requests.get(DATA_URL, timeout=60)
        response.raise_for_status()

        with open("online_retail.zip", "wb") as file:
            file.write(response.content)

        with zipfile.ZipFile("online_retail.zip", "r") as archive:
            archive.extractall("dataset")

        for root, dirs, files in os.walk("dataset"):
            for filename in files:
                if filename.lower().endswith(".xlsx"):
                    os.replace(
                        os.path.join(root, filename),
                        DATA_FILE
                    )
                    break

    run_pipeline(
        input_file=DATA_FILE,
        db_path=DB_PATH
    )

    st.success("Retail database created successfully!")


# Load analytics
try:

    metrics = get_business_metrics(DB_PATH)
    products = get_top_products(DB_PATH)
    countries = get_top_countries(DB_PATH)
    monthly_data = get_monthly_revenue(DB_PATH)

except Exception as error:

    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# KPI cards
st.header("Business Performance Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"£{metrics.iloc[0]['total_revenue']:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{metrics.iloc[0]['total_orders']:,}"
)

col3.metric(
    "Total Customers",
    f"{metrics.iloc[0]['total_customers']:,}"
)

col4.metric(
    "Average Order Value",
    f"£{metrics.iloc[0]['average_order_value']:,.2f}"
)


st.divider()


# Product and country analysis
st.header("Sales Performance Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Top 10 Products by Revenue")

    st.dataframe(
        products,
        use_container_width=True,
        hide_index=True
    )

with col2:

    st.subheader("Top 10 Countries by Revenue")

    st.dataframe(
        countries,
        use_container_width=True,
        hide_index=True
    )


st.divider()


# Monthly revenue chart
st.header("Monthly Revenue Trend")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    monthly_data["month"],
    monthly_data["monthly_revenue"],
    marker="o"
)

ax.set_xlabel("Month")
ax.set_ylabel("Revenue (£)")
ax.set_title("Monthly Revenue Performance")

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

st.divider()

st.caption(
    "Business Intelligence & MLOps Platform | "
    "Python | SQL | Pandas | Streamlit"
)
