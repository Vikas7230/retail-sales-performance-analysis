-- ============================================================
-- RETAIL SALES PERFORMANCE ANALYSIS
-- Author: Vikas Mandal
-- Dataset: Superstore Sales Dataset
-- Tool: SQLite
-- ============================================================

-- STEP 1: Create the main table
CREATE TABLE IF NOT EXISTS superstore (
    order_id TEXT,
    order_date TEXT,
    ship_date TEXT,
    ship_mode TEXT,
    customer_id TEXT,
    customer_name TEXT,
    segment TEXT,
    country TEXT,
    city TEXT,
    state TEXT,
    region TEXT,
    product_id TEXT,
    category TEXT,
    sub_category TEXT,
    product_name TEXT,
    sales REAL,
    quantity INTEGER,
    discount REAL,
    profit REAL
);

-- ============================================================
-- ANALYSIS 1: Total Revenue, Profit and Orders Overview
-- ============================================================
SELECT
    COUNT(DISTINCT order_id)        AS total_orders,
    ROUND(SUM(sales), 2)            AS total_revenue,
    ROUND(SUM(profit), 2)           AS total_profit,
    ROUND(AVG(sales), 2)            AS avg_order_value,
    ROUND((SUM(profit)/SUM(sales)) * 100, 2) AS profit_margin_pct
FROM superstore;

-- ============================================================
-- ANALYSIS 2: Top 10 Products by Revenue
-- ============================================================
SELECT
    product_name,
    ROUND(SUM(sales), 2)    AS total_sales,
    ROUND(SUM(profit), 2)   AS total_profit,
    SUM(quantity)           AS units_sold
FROM superstore
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

-- ============================================================
-- ANALYSIS 3: Sales & Profit by Region
-- ============================================================
SELECT
    region,
    ROUND(SUM(sales), 2)                            AS total_sales,
    ROUND(SUM(profit), 2)                           AS total_profit,
    ROUND((SUM(profit)/SUM(sales)) * 100, 2)        AS profit_margin_pct,
    COUNT(DISTINCT order_id)                         AS total_orders
FROM superstore
GROUP BY region
ORDER BY total_sales DESC;

-- ============================================================
-- ANALYSIS 4: Monthly Sales Trend
-- ============================================================
SELECT
    SUBSTR(order_date, 1, 7)    AS month,
    ROUND(SUM(sales), 2)        AS monthly_sales,
    ROUND(SUM(profit), 2)       AS monthly_profit,
    COUNT(DISTINCT order_id)    AS orders_count
FROM superstore
GROUP BY month
ORDER BY month;

-- ============================================================
-- ANALYSIS 5: Sales by Category and Sub-Category
-- ============================================================
SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2)    AS total_sales,
    ROUND(SUM(profit), 2)   AS total_profit,
    SUM(quantity)           AS units_sold
FROM superstore
GROUP BY category, sub_category
ORDER BY category, total_sales DESC;

-- ============================================================
-- ANALYSIS 6: Customer Segment Performance
-- ============================================================
SELECT
    segment,
    COUNT(DISTINCT customer_id)                      AS unique_customers,
    ROUND(SUM(sales), 2)                             AS total_sales,
    ROUND(AVG(sales), 2)                             AS avg_order_value,
    ROUND((SUM(profit)/SUM(sales)) * 100, 2)         AS profit_margin_pct
FROM superstore
GROUP BY segment
ORDER BY total_sales DESC;

-- ============================================================
-- ANALYSIS 7: Impact of Discount on Profit
-- (Key business insight — high discounts kill profit)
-- ============================================================
SELECT
    CASE
        WHEN discount = 0           THEN 'No Discount'
        WHEN discount <= 0.10       THEN 'Low (1-10%)'
        WHEN discount <= 0.30       THEN 'Medium (11-30%)'
        ELSE                             'High (30%+)'
    END AS discount_band,
    COUNT(*)                        AS order_count,
    ROUND(AVG(profit), 2)           AS avg_profit,
    ROUND(SUM(profit), 2)           AS total_profit
FROM superstore
GROUP BY discount_band
ORDER BY avg_profit DESC;

-- ============================================================
-- ANALYSIS 8: Top 5 Loss-Making States
-- (Important for risk analysis)
-- ============================================================
SELECT
    state,
    ROUND(SUM(sales), 2)    AS total_sales,
    ROUND(SUM(profit), 2)   AS total_profit
FROM superstore
GROUP BY state
ORDER BY total_profit ASC
LIMIT 5;

-- ============================================================
-- ANALYSIS 9: Shipping Mode Preference by Segment
-- ============================================================
SELECT
    segment,
    ship_mode,
    COUNT(*) AS order_count,
    ROUND(AVG(sales), 2) AS avg_order_value
FROM superstore
GROUP BY segment, ship_mode
ORDER BY segment, order_count DESC;

-- ============================================================
-- ANALYSIS 10: Year-over-Year Growth
-- ============================================================
SELECT
    SUBSTR(order_date, 7, 4)    AS year,
    ROUND(SUM(sales), 2)        AS total_sales,
    ROUND(SUM(profit), 2)       AS total_profit,
    COUNT(DISTINCT order_id)    AS total_orders
FROM superstore
GROUP BY year
ORDER BY year;