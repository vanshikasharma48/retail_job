import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(
    page_title="Retail Sales Dashboard",
    layout="wide"
)

st.title("📊 Retail Sales Analytics Dashboard")

st.write("Welcome to Sales Analytics Dashboard")
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+mysqlconnector://root:1234@localhost/ecommerce_project"
)
customers = pd.read_sql("SELECT * FROM customers", engine)
orders = pd.read_sql("SELECT * FROM orders", engine)
order_details = pd.read_sql("SELECT * FROM order_details", engine)
products = pd.read_sql("SELECT * FROM products", engine)
df = orders.merge(customers, on="customer_id")
df = df.merge(order_details, on="order_id")
df = df.merge(products, on="product_id")

df["revenue"] = df["quantity"] * df["selling_price"]
st.sidebar.header("Filters")

city = st.sidebar.selectbox(
    "Select City",
    ["All"] + list(df["city"].unique())
)

category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + list(df["category"].unique())
)
filtered_df = df.copy()

if city != "All":
    filtered_df = filtered_df[filtered_df["city"] == city]

if category != "All":
    filtered_df = filtered_df[
        filtered_df["category"] == category
    ]
    st.header("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Revenue",
    int(filtered_df["revenue"].sum())
)

col2.metric(
    "Total Orders",
    filtered_df["order_id"].nunique()
)

col3.metric(
    "Total Customers",
    filtered_df["customer_id"].nunique()
)
category_sales = (
    filtered_df.groupby("category")["revenue"]
    .sum()
    .reset_index()
)

fig, ax = plt.subplots()

sns.barplot(
    data=category_sales,
    x="category",
    y="revenue",
    ax=ax
)

st.pyplot(fig)
trend = (
    filtered_df.groupby("order_date")["revenue"]
    .sum()
)

fig2, ax2 = plt.subplots()
trend.plot(ax=ax2)

st.pyplot(fig2)