.mode markdown

-- Q3. How much more (or less) each region pays than the national average, last 12 months

WITH nat AS (
    SELECT commodity, price_month, price_php AS national_php
    FROM fact_retail_prices
    WHERE geo_name ILIKE '%philippines%'
)

SELECT g.geo_name AS region,
        ROUND(AVG(f.price_php), 1) AS avg_region_php,
        ROUND(AVG(national_php), 1) AS avg_national_php,
        ROUND(AVG(100.0 * (f.price_php - national_php) / national_php), 1) AS avg_premium_pct
FROM fact_retail_prices AS f
INNER JOIN dim_geolocation AS g USING(geo_name)
INNER JOIN nat USING(commodity, price_month)
WHERE g.geo_level = 'region'
    AND f.price_month >= (SELECT MAX(price_month) FROM fact_retail_prices) - INTERVAL 11 MONTH
GROUP BY g.geo_name
ORDER BY avg_premium_pct DESC;