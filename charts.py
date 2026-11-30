
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

DB_FILE = "database/sales.db"
CHART_FOLDER = "static/charts"

os.makedirs(CHART_FOLDER, exist_ok=True)

sns.set_theme(style="whitegrid")


def generate_charts():

    connection = sqlite3.connect(DB_FILE)

    print("Generating sales analysis charts...")

    # 1. Monthly Revenue Trend
    monthly = pd.read_sql_query("""
        SELECT Year, Month,
               SUM(Revenue) AS Revenue
        FROM sales
        GROUP BY Year, Month
        ORDER BY Year, Month
    """, connection)

    monthly["Period"] = (
        monthly["Year"].astype(str) + "-" +
        monthly["Month"].astype(str).str.zfill(2)
    )

    plt.figure(figsize=(12, 5))
    sns.lineplot(data=monthly, x="Period", y="Revenue", marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{CHART_FOLDER}/monthly_revenue.png")
    plt.close()

    # 2. Top 10 Products
    products = pd.read_sql_query("""
        SELECT Description,
               SUM(Revenue) AS Revenue
        FROM sales
        GROUP BY Description
        ORDER BY Revenue DESC
        LIMIT 10
    """, connection)

    plt.figure(figsize=(11, 6))
    sns.barplot(data=products, x="Revenue", y="Description")
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Revenue")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig(f"{CHART_FOLDER}/top_products.png")
    plt.close()

    # 3. Top 10 Countries
    countries = pd.read_sql_query("""
        SELECT Country,
               SUM(Revenue) AS Revenue
        FROM sales
        GROUP BY Country
        ORDER BY Revenue DESC
        LIMIT 10
    """, connection)

    plt.figure(figsize=(11, 6))
    sns.barplot(data=countries, x="Revenue", y="Country")
    plt.title("Top 10 Countries by Revenue")
    plt.xlabel("Revenue")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.savefig(f"{CHART_FOLDER}/top_countries.png")
    plt.close()

    # 4. Monthly Order Count
    orders = pd.read_sql_query("""
        SELECT Year, Month,
               COUNT(DISTINCT InvoiceNo) AS Orders
        FROM sales
        GROUP BY Year, Month
        ORDER BY Year, Month
    """, connection)

    orders["Period"] = (
        orders["Year"].astype(str) + "-" +
        orders["Month"].astype(str).str.zfill(2)
    )

    plt.figure(figsize=(12, 5))
    sns.barplot(data=orders, x="Period", y="Orders")
    plt.title("Monthly Order Count")
    plt.xlabel("Month")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{CHART_FOLDER}/monthly_orders.png")
    plt.close()

    connection.close()

    print("\nAll 4 charts generated successfully!")

    print("Charts saved in:", CHART_FOLDER)


if __name__ == "__main__":
    generate_charts()
