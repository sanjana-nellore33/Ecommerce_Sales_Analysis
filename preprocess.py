
import pandas as pd
import os

# File paths
INPUT_FILE = "data/raw/Online Retail.csv"
OUTPUT_FILE = "data/processed/cleaned_online_retail.csv"


def preprocess_data():

    print("Starting data preprocessing...")

    # Load dataset
    df = pd.read_csv(INPUT_FILE, low_memory=False)

    print("\nOriginal dataset shape:", df.shape)

    # 1. Remove duplicate records
    df = df.drop_duplicates()

    # 2. Handle missing values
    required_columns = [
        "InvoiceNo", "StockCode", "InvoiceDate",
        "Quantity", "UnitPrice", "Country"
    ]

    df = df.dropna(subset=required_columns)

    # Fill missing product descriptions
    df["Description"] = df["Description"].fillna("Unknown")

    # 3. Standardize text data
    text_columns = ["InvoiceNo", "StockCode", "Description", "Country"]

    for column in text_columns:
        df[column] = (
            df[column]
            .astype(str)
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

    # Standardize product descriptions
    df["Description"] = df["Description"].str.upper()

    # Standardize country names
    df["Country"] = df["Country"].str.title()

    # Preserve the dataset's original EIRE naming
    df["Country"] = df["Country"].replace({"Eire": "EIRE"})

    # 4. Convert data types
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    df = df.dropna(
        subset=["InvoiceDate", "Quantity", "UnitPrice"]
    )

    # 5. Remove cancelled invoices
    df = df[
        ~df["InvoiceNo"].str.startswith("C", na=False)
    ]

    # 6. Remove invalid quantities and prices
    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ]

    # 7. Handle outliers using IQR method
    for column in ["Quantity", "UnitPrice"]:

        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

        df = df[
            (df[column] >= lower_limit) &
            (df[column] <= upper_limit)
        ]

    # 8. Create Revenue column
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # 9. Extract date-related information
    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month
    df["MonthName"] = df["InvoiceDate"].dt.strftime("%B")
    df["Hour"] = df["InvoiceDate"].dt.hour

    # 10. Save cleaned dataset
    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nPreprocessing completed successfully!")
    print("Cleaned dataset shape:", df.shape)
    print("Remaining missing values:", df.isnull().sum().sum())
    print("Remaining duplicates:", df.duplicated().sum())

    print("\nCountry names after standardization:")
    print(sorted(df["Country"].unique()))

    print("\nText standardization completed successfully!")

    print("Cleaned file saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    preprocess_data()
