
import pandas as pd
import sqlite3
import os

# File paths
CSV_FILE = "data/processed/cleaned_online_retail.csv"
DB_FILE = "database/sales.db"

def setup_database():

    print("Connecting to SQLite database...")

    # Create database folder if it doesn't exist
    os.makedirs("database", exist_ok=True)

    # Load cleaned dataset
    df = pd.read_csv(CSV_FILE)

    # Connect to SQLite
    connection = sqlite3.connect(DB_FILE)

    # Store dataset in a SQL table
    df.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    # Check number of records
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM sales")
    total_records = cursor.fetchone()[0]

    connection.close()

    print("\nDatabase created successfully!")
    print("Table name: sales")
    print("Total records inserted:", total_records)
    print("Database location:", DB_FILE)


if __name__ == "__main__":
    setup_database()
