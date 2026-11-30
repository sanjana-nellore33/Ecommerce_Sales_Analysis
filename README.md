
# E-Commerce Sales Analysis

A Python-based web application for analyzing e-commerce sales data and generating business insights.

## Project Overview

This project analyzes the Online Retail dataset obtained from Kaggle. It identifies revenue trends, popular products, customer activity and country-wise sales performance.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Flask
- SQLite
- HTML and CSS

## Project Features

- Data cleaning and preprocessing
- Missing value and duplicate handling
- Outlier handling using IQR
- Revenue calculation
- SQLite database storage
- SQL-based sales analysis
- Interactive dashboard
- Four sales visualizations
- Business insights
- Transaction data display

## Dataset

Online Retail dataset.

Original records: 541,909

Cleaned records: 460,251

## Visualizations

1. Monthly Revenue Trend
2. Top 10 Products by Revenue
3. Top 10 Countries by Revenue
4. Monthly Order Count

## Database

Database: SQLite

Table: sales

SQL queries include:

- Total revenue
- Total orders
- Top products
- Country-wise revenue
- Monthly revenue
- Average order value
- Top customers
- Products by quantity

## Run Locally

1. Create a virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Generate the cleaned dataset:

   python preprocess.py

4. Create the database:

   python database/db_setup.py

5. Generate charts:

   python charts.py

6. Start the application:

   python app.py

7. Open http://127.0.0.1:5000

## Deployment

The application is configured for deployment using Render and Gunicorn.
