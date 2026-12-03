"""Turn raw PSA JSON into clean Parquet tables in the processed layer."""

import io
import json

import boto3
import pandas as pd

import config

MONTHS = {}

for i, name in enumerate(["January", "February", "March", "April", "May",
                        "June", "July", "August", "September", "October",
                        "November", "December"], start=1):
    MONTHS[name] = i

def read_json(s3, key: str) -> dict:
    obj = s3.get_object(Bucket=config.S3_BUCKET, Key=key)
    return json.loads(obj["Body"].read())


def write_parquet(s3, df: pd.DataFrame, key: str) -> None:
    buffer = io.BytesIO()
    df.to_parquet(buffer, index=False)
    s3.put_object(Bucket=config.S3_BUCKET, Key=key, Body=buffer.getvalue())
    print(f"    [write] {len(df):,} rows -> s3://{config.S3_BUCKET}/{key}")


def clean_geo_name(name: str) -> str:
    return name.lstrip(". ").strip()


def geo_level(raw_name: str) -> str:
    """Will adjust to what was found in 2a"""
    
    if raw_name.strip().upper() == "PHILIPPINES":
        return "national"

    if raw_name.startswith(".."):
        return "province"

    return "region"


REGION_PATTERN = r"region|\(NCR\)|\(CAR\)|BARMM|MIMAROPA"
CITY_PATTERN = r"^City of| City$"

# Manual fixes for names the rules get wrong. Add in level_overrides if the check below fails
LEVEL_OVERRIDES = {
    # "Place": "province",
}

def build_dim_geolocation(metadata: dict) -> pd.DataFrame:
    var = None
    for v in metadata["variables"]:
        if v["text"].lower() == "geolocation":
            var = v
            break

    geo_names = []
    for n in var["valueTexts"]:
        cleaned = clean_geo_name(n)
        geo_names.append(cleaned)
    
    dim = pd.DataFrame({"geo_name": geo_names})
    dim["sort_order"] = range(len(dim))
    name = dim["geo_name"]

    # 1. Label each row's level
    dim["geo_level"] = "province"
    dim.loc[name.str.contains(REGION_PATTERN, case=False), "geo_level"] = "region"
    dim.loc[name.str.contains(CITY_PATTERN, case=False), "geo_level"] = "city"
    dim.loc[name == "PHILIPPINES", "geo_level"] = "national"

    for place, level in LEVEL_OVERRIDES.items():
        dim.loc[name == place, "geo_level"] = level

    # 2. Carry each region's name down to the rows below it
    dim["region"] = name.where(dim["geo_level"] ==  "region").ffill()
    dim.loc[dim["geo_level"] == "national", "region"] = None

    # 3. Sanity Check: the Ph has 17 regions
    n_regions = (dim["geo_level"] == "region").sum()
    if not 17 <= n_regions <= 18:
        regions = dim.loc[dim["geo_level"] == "region", "geo_name"].tolist()
        raise ValueError(f"Expected 17 regions, found {n_regions}: {regions}")

    print(f"    [geo] {dim['geo_level'].value_counts().to_dict()}")
    return dim 


def to_long(data: dict, metadata: dict, group: str) -> pd.DataFrame:
    """One row per (geolocation, commodity, year, period), with labels instead
        of codes"""    
    
    labels = {}
    for v in metadata["variables"]:
        code = v["code"]
        labels[code] = dict(zip(v["values"], v["valueTexts"]))

    names = {}
    for v in metadata["variables"]:
        code = v["code"]
        names[code] = v["text"].lower()

    dim_codes = []
    for c in data["columns"]:
        if c["type"] != "c":
            dim_codes.append(c["code"])

    rows = []
    for record in data["data"]:
        row = {}
        for code, key in zip(dim_codes, record["key"]):
            row[names[code]] = labels[code].get(key, key)

        row["price_raw"] = record["values"][0]
        rows.append(row)
    
    df = pd.DataFrame(rows)
    df["commodity_group"] = group
    return df


def clean_prices(df: pd.DataFrame) -> pd.DataFrame:
    start = len(df)

    # 1. ".." and other non-numbers become NaN, then are dropped
    df["price_php"] = pd.to_numeric(df["price_raw"], errors="coerce")
    missing = df["price_php"].isna().sum()
    df = df.dropna(subset=["price_php"])

    # 2. Monthly periods only
    df["month"] = df["period"].str.strip().map(MONTHS)
    df = df.dropna(subset=["month"]).copy()

    # 3. Real date column
    df["price_month"] = pd.to_datetime(
        {"year": df["year"].astype(int), "month": df["month"].astype(int),
         "day": 1})

    # 4. Clean keys
    df["geo_name"] = df["geolocation"].map(clean_geo_name)
    df["commodity"] = df["commodity"].str.strip()

    # 5. Impossible values
    df = df[df["price_php"] > 0]

    df = df[["geo_name", "commodity", "commodity_group", "price_month", "price_php"]]
    dupes = df.duplicated(subset=["geo_name", "commodity", "price_month"]).sum()

    print(f"    [clean] {start:,} in, {len(df):,} out, {missing:,} missing('...'), {dupes:,} duplicates")
    return df.reset_index(drop=True)


def main() -> None:
    session = boto3.Session(profile_name=config.AWS_PROFILE, region_name=config.AWS_REGION)
    s3 = session.client("s3")
    geo_dims, commodity_dims = [], []

    for group in config.PSA_TABLES:
        print(f"[table] {group}")
        prefix = f"{config.RAW_PREFIX}/table={group}/"
        metadata = read_json(s3, prefix + "metadata.json")

        listing = s3.list_objects_v2(Bucket=config.S3_BUCKET, Prefix=prefix)
        
        year_keys = []
        for o in listing.get("Contents", []):
            if o["Key"].endswith("/data.json"):
                year_keys.append(o["Key"])

        frames = []
        for key in year_keys:
            raw_data = read_json(s3, key)
            df = to_long(raw_data, metadata, group)
            frames.append(df)

        prices = clean_prices(pd.concat(frames, ignore_index=True))

        write_parquet(s3, prices, f"{config.PROC_PREFIX}/retail_prices/table={group}/prices.parquet")

        geo_dims.append(build_dim_geolocation(metadata))
        commodity_dims.append(prices[["commodity", "commodity_group"]].drop_duplicates())

    dim_geo = pd.concat(geo_dims).drop_duplicates(subset="geo_name").reset_index(drop=True)
    dim_commodity = pd.concat(commodity_dims).drop_duplicates().reset_index(drop=True)
    write_parquet(s3, dim_geo, f"{config.PROC_PREFIX}/dim_geolocation/geolocation.parquet")
    write_parquet(s3, dim_commodity, f"{config.PROC_PREFIX}/dim_commodity/commodity.parquet")
    print("Transform complete")



if __name__ == "__main__":
    main()