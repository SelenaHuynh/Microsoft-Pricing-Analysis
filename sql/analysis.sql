-- Revenue by product category
SELECT
    product_category,
    SUM(revenue) AS total_revenue,
    SUM(units_sold) AS total_units
FROM retail_sales_2025
GROUP BY product_category
ORDER BY total_revenue DESC;
-- Price band analysis
SELECT
    CASE
        WHEN price < 800 THEN 'Low'
        WHEN price BETWEEN 800 AND 1500 THEN 'Mid'
        ELSE 'High'
    END AS price_band,
    SUM(units_sold) AS total_units,
    SUM(revenue) AS total_revenue
FROM retail_sales_2025
GROUP BY price_band
ORDER BY total_revenue DESC;
-- Engagement vs sales
SELECT
    product_name,
    AVG(demo_count) AS avg_demos,
    AVG(units_sold) AS avg_units
FROM retail_sales_2025
GROUP BY product_name
ORDER BY avg_demos DESC;
