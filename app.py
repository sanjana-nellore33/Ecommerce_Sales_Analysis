
from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

DB_FILE = "database/sales.db"


def get_connection():
    connection = sqlite3.connect(DB_FILE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def index():

    connection = get_connection()

    # Dashboard statistics
    stats = connection.execute("""
        SELECT
            ROUND(SUM(Revenue), 2) AS total_revenue,
            COUNT(DISTINCT InvoiceNo) AS total_orders,
            COUNT(DISTINCT CustomerID) AS total_customers,
            COUNT(*) AS total_transactions
        FROM sales
    """).fetchone()

    # Top 5 products
    products = connection.execute("""
        SELECT Description,
               ROUND(SUM(Revenue), 2) AS Revenue
        FROM sales
        GROUP BY Description
        ORDER BY Revenue DESC
        LIMIT 5
    """).fetchall()

    # Top 5 countries
    countries = connection.execute("""
        SELECT Country,
               ROUND(SUM(Revenue), 2) AS Revenue
        FROM sales
        GROUP BY Country
        ORDER BY Revenue DESC
        LIMIT 5
    """).fetchall()

    # Business Insight 1: Best-selling product by revenue
    top_product = connection.execute("""
        SELECT Description
        FROM sales
        GROUP BY Description
        ORDER BY SUM(Revenue) DESC
        LIMIT 1
    """).fetchone()

    # Business Insight 2: Highest revenue country
    top_country = connection.execute("""
        SELECT Country
        FROM sales
        GROUP BY Country
        ORDER BY SUM(Revenue) DESC
        LIMIT 1
    """).fetchone()

    # Business Insight 3: Average order value
    average_order_value = connection.execute("""
        SELECT ROUND(
            SUM(Revenue) * 1.0 /
            COUNT(DISTINCT InvoiceNo), 2
        ) AS average_value
        FROM sales
    """).fetchone()

    connection.close()

    insights = {
        "top_product": top_product["Description"],
        "top_country": top_country["Country"],
        "average_order_value": average_order_value["average_value"]
    }

    return render_template(
        "index.html",
        stats=stats,
        products=products,
        countries=countries,
        insights=insights
    )


@app.route("/data")
def data():

    connection = get_connection()

    records = connection.execute("""
        SELECT InvoiceNo, Description, Quantity,
               UnitPrice, Revenue, Country
        FROM sales
        LIMIT 100
    """).fetchall()

    connection.close()

    return render_template("data.html", records=records)


@app.route("/charts")
def charts():

    chart_files = [
        "monthly_revenue.png",
        "top_products.png",
        "top_countries.png",
        "monthly_orders.png"
    ]

    return render_template(
        "charts.html",
        chart_files=chart_files
    )


@app.route("/setup")
def setup():

    return render_template("setup.html")


if __name__ == "__main__":
    app.run(debug=True)
