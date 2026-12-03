-- Q2. National month-over-month change per commodity (window function LAG)

WITH price_history AS (
    SELECT price_month, price_php,
    LAG(price_php) OVER (PARTITION BY commodity ORDER BY price_month) AS prev_price
    FROM fact_retail_prices
)

SELECT commodity, price_month, price_php, 
        ROUND(100.0 * (price_php - prev_price) / prev_price, 1) AS mom_pct
FROM fact_retail_prices 
INNER JOIN price_history USING (price_month, price_php)
WHERE geo_name ILIKE 'philippines'
ORDER BY mom_pct DESC, commodity, price_month DESC
LIMIT 10;