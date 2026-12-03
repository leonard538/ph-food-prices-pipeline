import os
from dotenv import load_dotenv

load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE")
AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET = os.environ["S3_BUCKET"]
START_YEAR = int(os.getenv("START_YEAR", "2020"))
END_YEAR = int(os.getenv("END_YEAR", "2026"))
YEARS = list(range(START_YEAR, END_YEAR + 1))
DUCKDB_PATH = os.getenv("DUCKDB_PATH", "data/warehouse.duckdb")

PSA_API_BASE = "https://openstat.psa.gov.ph/PXWeb/api/v1/en"

# Commodity group -> API path of its table
# Confirm each table ID in the OpenStat browser before running (see "The data")

PSA_TABLES = {
    "fish": "DB/2M/2018/0042M4ARA11.px",
    # "cereals": "DB/2M/2018/<table id>.px",
    # "meat": "DB/2M/2018/<table id>.px",
    # "poultry": "DB/2M/2018/<table id>.px",
}

RAW_PREFIX = "raw/psa_retail_prices"
PROC_PREFIX = "processed"

