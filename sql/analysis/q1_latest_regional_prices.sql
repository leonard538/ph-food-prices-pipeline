.mode markdown

-- Q1. Latest price of a commodity in every region, most expensive first

WITH latest AS (
    SELECT MAX(price_month) AS m
    FROM fact_retail_prices
)

SELECT g.geo_name AS region, f.commodity, f.price_php, f.price_month
FROM fact_retail_prices AS f
INNER JOIN dim_geolocation AS g
    USING (geo_name)
INNER JOIN latest AS l ON f.price_month = l.m
WHERE g.geo_level = 'region' 
    AND f.commodity ILIKE '%catfish%'
ORDER BY f.price_php DESC; 