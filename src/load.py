"""Load processed Parquet from s3 into a local DuckDB warehouse"""
from pathlib import Path

import duckdb

import config

def connect() -> duckdb.DuckDBPyConnection:
    Path(config.DUCKDB_PATH).parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(config.DUCKDB_PATH)
    con.execute("INSTALL httpfs; LOAD httpfs; INSTALL aws; LOAD aws;")
    con.execute(f"""
        CREATE OR REPLACE SECRET s3_secret (
            TYPE s3, 
            PROVIDER credential_chain,
            PROFILE '{config.AWS_PROFILE}',
            REGION '{config.AWS_REGION}'
        );
    """)
    return con


def main() -> None:
    con = connect()
    base = f"s3://{config.S3_BUCKET}/{config.PROC_PREFIX}"

    con.execute(f"""
        CREATE OR REPLACE TABLE fact_retail_prices AS
        SELECT * FROM read_parquet('{base}/retail_prices/*/prices.parquet');
    """)

    con.execute(f"""
        CREATE OR REPLACE TABLE dim_geolocation AS
        SELECT * FROM read_parquet('{base}/dim_geolocation/geolocation.parquet');
    """)

    con.execute(f"""
        CREATE OR REPLACE TABLE dim_commodity AS
        SELECT * FROM read_parquet('{base}/dim_commodity/commodity.parquet');
    """)

    for table in ["fact_retail_prices", "dim_geolocation", "dim_commodity"]:
        rows = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"[load] {table}: {rows:,} rows")

    con.close()



if __name__ == "__main__":
    main()