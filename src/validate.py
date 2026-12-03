"""Data quality checks. Each query returns the number of offending rows; 0 = pass."""

import sys

import duckdb

import config

CHECKS = {
    "fact table is not empty":
        "SELECT CASE WHEN COUNT(*) = 0 THEN 1 ELSE 0 END FROM fact_retail_prices",
    
    "one price per place, commodity and month":
        """SELECT COUNT(*) FROM (
            SELECT geo_name, commodity, price_month FROM fact_retail_prices
            GROUP BY ALL 
            HAVING COUNT(*) > 1)""",
    
    "prices are positive and below PHP 5,000/kg":
        "SELECT COUNT(*) FROM fact_retail_prices WHERE price_php <= 0 OR price_php >= 5000",
    
    "every geolocation exist in dim_geolocation":
        """SELECT COUNT(*) FROM fact_retail_prices f
            LEFT JOIN dim_geolocation g USING (geo_name)
            WHERE g.geo_name IS NULL""",
    
    "every commodity exist in dim_commodity":
        """SELECT COUNT(*) FROM fact_retail_prices f
            LEFT JOIN dim_commodity c USING(commodity, commodity_group)
            WHERE c.commodity IS NULL""",
}

WARNINGS = {
    "latest month is within the last 6 months":
        """SELECT CASE WHEN MAX(price_month) < current_date - INTERVAL 6 MONTH
            THEN 1 ELSE 0 END FROM fact_retail_prices""",
}



def run(con, checks: dict, level: str) -> int:
    failure = 0
    for name, sql in checks.items():
        print(name)
        bad = con.execute(sql).fetchone()[0]
        status = "PASS" if bad == 0 else level
        if bad != 0:
            failure += 1
        print(f"[{status}] {name} ({bad:,} offending rows)")

    return failure



def main() -> None:
    con = duckdb.connect(config.DUCKDB_PATH, read_only=True)
    failures = run(con, CHECKS, "FAIL")
    run(con, WARNINGS, "WARN")
    con.close()
    sys.exit(1 if failures else 0)



if __name__ == "__main__":
    main()