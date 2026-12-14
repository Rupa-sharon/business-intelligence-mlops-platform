
-- 1. Total revenue
SELECT ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales;

-- 2. Top 10 products
SELECT
    Description,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales
GROUP BY Description
ORDER BY Total_Revenue DESC
LIMIT 10;

-- 3. Top 10 countries
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS Total_Revenue
FROM sales
GROUP BY Country
ORDER BY Total_Revenue DESC
LIMIT 10;

-- 4. Monthly revenue
SELECT
    strftime('%Y-%m', InvoiceDate) AS Month,
    ROUND(SUM(Revenue), 2) AS Monthly_Revenue
FROM sales
GROUP BY Month
ORDER BY Month;
