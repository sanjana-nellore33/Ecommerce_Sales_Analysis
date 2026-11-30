
-- E-Commerce Sales Analysis
-- SQL Queries (SQLite)

-- 1. Total Revenue
SELECT
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales;


-- 2. Total Orders
SELECT
    COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM sales;


-- 3. Top 10 Products by Revenue
SELECT
    Description,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales
GROUP BY Description
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 4. Country-wise Revenue
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales
GROUP BY Country
ORDER BY Total_Revenue DESC;


-- 5. Monthly Revenue
SELECT
    Year,
    Month,
    MonthName,
    ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM sales
GROUP BY Year, Month, MonthName
ORDER BY Year, Month;


-- 6. Average Order Value
SELECT
    ROUND(
        SUM(Revenue) * 1.0 / COUNT(DISTINCT InvoiceNo),
        2
    ) AS Average_Order_Value
FROM sales;


-- 7. Top 10 Customers by Spending
SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS Total_Spending
FROM sales
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY Total_Spending DESC
LIMIT 10;


-- 8. Top 10 Products by Quantity Sold
SELECT
    Description,
    SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY Description
ORDER BY Total_Quantity DESC
LIMIT 10;
