import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# Connect to database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="retail_project"
)

print("Connected Successfully ✅")
# Load tables
customers = pd.read_sql("SELECT * FROM customers", conn)
orders = pd.read_sql("SELECT * FROM orders", conn)
order_details = pd.read_sql("SELECT * FROM order_details", conn)
products = pd.read_sql("SELECT * FROM products", conn)

# Merge tables
df = orders.merge(customers, on="customer_id")
df = df.merge(order_details, on="order_id")
df = df.merge(products, on="product_id")

# Create revenue column
df["revenue"] = df["quantity"] * df["selling_price"]

print(df.head())
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

category_sales = df.groupby("category")["revenue"].sum().reset_index()

print("\nRevenue by Category:")
print(category_sales)
top_customers = (
    df.groupby("customer_name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop Customers:")
print(top_customers)
daily_sales = df.groupby("order_date")["revenue"].sum()

print("\nDaily Sales:")
print(daily_sales)

plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], kde=True)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.show()
category_sales = df.groupby("category")["revenue"].sum().reset_index()

plt.figure(figsize=(8,5))
sns.barplot(data=category_sales, x="category", y="revenue")
plt.title("Revenue by Category")
plt.xticks(rotation=45)
plt.show()
top_customers = (
    df.groupby("customer_name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

plt.figure(figsize=(8,5))
top_customers.plot(kind="bar")
plt.title("Top 5 Customers by Revenue")
plt.ylabel("Revenue")
plt.show()
daily_sales = df.groupby("order_date")["revenue"].sum()

plt.figure(figsize=(8,5))
daily_sales.plot()
plt.title("Daily Sales Trend")
plt.ylabel("Revenue")
plt.xlabel("Date")
plt.show()
plt.figure(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()