
from flask import Flask, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)

# ----------------------------------
# DATABASE CONFIGURATION
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "database" / "sales.db"

# Dashboard cache
DASHBOARD_CACHE = None


# ----------------------------------
# DATABASE CONNECTION
# ----------------------------------

def get_connection():

    connection = sqlite3.connect(
        str(DB_FILE),
        timeout=30
    )

    connection.row_factory = sqlite3.Row

    return connection


# ----------------------------------
# DATABASE INDEXES
# ----------------------------------

def create_database_indexes():

    if not DB_FILE.exists():
        print("Database file not found:", DB_FILE)
        return

    connection = get_connection()

    try:

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sales_invoice
            ON sales (InvoiceNo)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sales_customer
            ON sales (CustomerID)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sales_description_revenue
            ON sales (Description, Revenue)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sales_country_revenue
            ON sales (Country, Revenue)
        """)

        connection.commit()

        print("Database indexes are ready.")

    except sqlite3.Error as error:

        print("Index creation error:", error)

    finally:

        connection.close()


# Create indexes when the application starts
create_database_indexes()


# ----------------------------------
# DASHBOARD PAGE
# ----------------------------------

@app.route("/")
def index():

    global DASHBOARD_CACHE

    # Check whether dashboard results are already cached
    if DASHBOARD_CACHE is not None:

        print("Loading dashboard from cache...")

        return render_template(
            "index.html",
            stats=DASHBOARD_CACHE["stats"],
            products=DASHBOARD_CACHE["products"],
            countries=DASHBOARD_CACHE["countries"],
            insights=DASHBOARD_CACHE["insights"]
        )

    print("Calculating dashboard statistics...")

    connection = get_connection()

    try:

        # 1. Dashboard statistics
        stats = connection.execute("""
            SELECT
                ROUND(SUM(Revenue), 2) AS total_revenue,
                COUNT(DISTINCT InvoiceNo) AS total_orders,
                COUNT(DISTINCT CustomerID) AS total_customers,
                COUNT(*) AS total_transactions
            FROM sales
        """).fetchone()

        # 2. Top 5 products by revenue
        products = connection.execute("""
            SELECT
                Description,
                ROUND(SUM(Revenue), 2) AS Revenue
            FROM sales
            GROUP BY Description
            ORDER BY SUM(Revenue) DESC
            LIMIT 5
        """).fetchall()

        # 3. Top 5 countries by revenue
        countries = connection.execute("""
            SELECT
                Country,
                ROUND(SUM(Revenue), 2) AS Revenue
            FROM sales
            GROUP BY Country
            ORDER BY SUM(Revenue) DESC
            LIMIT 5
        """).fetchall()

        # Convert database rows into normal dictionaries
        stats = dict(stats)

        products = [
            dict(row) for row in products
        ]

        countries = [
            dict(row) for row in countries
        ]

        # 4. Calculate business insights
        total_revenue = stats["total_revenue"] or 0
        total_orders = stats["total_orders"] or 0

        average_order_value = (
            round(total_revenue / total_orders, 2)
            if total_orders > 0 else 0
        )

        top_product = (
            products[0]["Description"]
            if products else "Not available"
        )

        top_country = (
            countries[0]["Country"]
            if countries else "Not available"
        )

        insights = {
            "top_product": top_product,
            "top_country": top_country,
            "average_order_value": average_order_value
        }

        # 5. Save results in memory
        DASHBOARD_CACHE = {
            "stats": stats,
            "products": products,
            "countries": countries,
            "insights": insights
        }

    except sqlite3.Error as error:

        print("Dashboard database error:", error)

        return "Unable to load dashboard data. Please check the database.", 500

    finally:

        connection.close()

    # Display dashboard
    return render_template(
        "index.html",
        stats=DASHBOARD_CACHE["stats"],
        products=DASHBOARD_CACHE["products"],
        countries=DASHBOARD_CACHE["countries"],
        insights=DASHBOARD_CACHE["insights"]
    )


# ----------------------------------
# SALES DATA PAGE
# ----------------------------------

@app.route("/data")
def data():

    connection = get_connection()

    try:

        records = connection.execute("""
            SELECT
                InvoiceNo,
                Description,
                Quantity,
                UnitPrice,
                Revenue,
                Country
            FROM sales
            LIMIT 100
        """).fetchall()

    except sqlite3.Error as error:

        print("Sales data error:", error)

        return "Unable to load sales data.", 500

    finally:

        connection.close()

    return render_template(
        "data.html",
        records=records
    )


# ----------------------------------
# VISUALIZATIONS PAGE
# ----------------------------------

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


# ----------------------------------
# ABOUT PROJECT PAGE
# ----------------------------------

@app.route("/setup")
def setup():

    return render_template("setup.html")


# ----------------------------------
# RUN APPLICATION
# ----------------------------------

if __name__ == "__main__":

    app.run(debug=True)
