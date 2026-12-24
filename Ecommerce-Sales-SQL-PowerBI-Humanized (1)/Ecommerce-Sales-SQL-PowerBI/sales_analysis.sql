-- SQL queries for E-Commerce Sales & Profit Analysis
-- Table: sales_data (5,000 cleaned orders)

-- 1. Check if any duplicate Order IDs still exist
SELECT Order_ID, COUNT(*) AS cnt
FROM sales_data
GROUP BY Order_ID
HAVING COUNT(*) > 1;

-- 2. Overall sales, profit, orders, and margin percentage
SELECT 
    COUNT(DISTINCT Order_ID) AS Orders,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Margin_Pct
FROM sales_data;

-- 3. Monthly sales and profit trend
SELECT 
    SUBSTR(Order_Date, 1, 7) AS Month,
    COUNT(Order_ID) AS Orders,
    ROUND(SUM(Sales), 2) AS Monthly_Sales,
    ROUND(SUM(Profit), 2) AS Monthly_Profit
FROM sales_data
GROUP BY Month
ORDER BY Month;

-- 4. Sales and profit by region
SELECT 
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Margin_Pct
FROM sales_data
GROUP BY Region
ORDER BY Total_Profit DESC;

-- 5. Top 5 most profitable sub-categories using RANK()
WITH ranked_items AS (
    SELECT 
        Category,
        Sub_Category,
        ROUND(SUM(Sales), 2) AS Total_Sales,
        ROUND(SUM(Profit), 2) AS Total_Profit,
        RANK() OVER (ORDER BY SUM(Profit) DESC) AS profit_rank
    FROM sales_data
    GROUP BY Category, Sub_Category
)
SELECT * FROM ranked_items
WHERE profit_rank <= 5;

-- 6. Sub-categories losing money on high-discount orders
SELECT 
    Sub_Category,
    COUNT(Order_ID) AS Loss_Orders,
    ROUND(AVG(Discount) * 100, 1) AS Avg_Discount_Pct,
    ROUND(SUM(Profit), 2) AS Total_Loss
FROM sales_data
WHERE Profit < 0
GROUP BY Sub_Category
ORDER BY Total_Loss ASC;
