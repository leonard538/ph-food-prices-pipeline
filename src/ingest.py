"""Pull PSA OpenSTAT retail price tables via the PxWeb API and save raw JSON to S3."""
import json
import time
import boto3
from numpy import var
import requests
import config

MAX_CELLS = 100_000 # PSA's per-request limit

def request_with_retry(method: str, url: str, **kwargs) -> dict:
    """GET or POST with 3 attempts. Government APIs fail now and then; retries are normal."""
    for attempt in range(1, 4):
        try:
            resp = requests.request(method, url, timeout=60, **kwargs)
            resp.raise_for_status()
            return json.loads(resp.content.decode("utf-8-sig"))  # PSA adds a BOM
        except requests.RequestException as err:
            print(f" [retry {attempt}/3] {err}")
            time.sleep(5 * attempt)
    raise RuntimeError(f"Failed after 3 attempts: {url}")


def find_variable(metadata: dict, label: str) -> dict:
    for var in metadata["variables"]:
        if var["text"].lower() == label.lower():
            return var
    raise KeyError(f"No variable labelled {label!r}")


def build_query(metadata: dict, year: int) -> dict | None:
    """Select everything for one year. Returns None if the table has no such year."""

    year_var = find_variable(metadata, "Year")

    if str(year) not in year_var["valueTexts"]:
        return None
    year_code = year_var["values"][year_var["valueTexts"].index(str(year))]
    
    query, cells = [], 1
    for var in metadata["variables"]:
        if var["code"] == year_var["code"]:
            selection = {"filter": "item", "values": [year_code]}
        else:
            selection = {"filter": "all", "values": ["*"]}
            cells *= len(var["values"])
        query.append({"code": var["code"], "selection": selection})

    if cells > MAX_CELLS:
        raise ValueError(f"{cells:,} cells for {year}: split the request further")
    
    return {"query": query, "response": {"format": "json"}}


def put_json(s3, key: str, payload: dict) -> None:
    s3.put_object(Bucket=config.S3_BUCKET, Key=key,
                Body=json.dumps(payload).encode("utf-8"),
                ContentType="application/json")
    print(f" [upload] s3://{config.S3_BUCKET}/{key}")


def main() -> None:
    session = boto3.Session(profile_name=config.AWS_PROFILE, region_name=config.AWS_REGION)
    s3 = session.client("s3")

    for group, table_path in config.PSA_TABLES.items():
        print(f"[table] {group}")
        url = f"{config.PSA_API_BASE}/{table_path}"
        metadata = request_with_retry("GET", url)
        put_json(s3, f"{config.RAW_PREFIX}/table={group}/metadata.json", metadata)

        for year in config.YEARS:
            query = build_query(metadata, year)
            if query is None:
                print(f" [skip] {year} not published yet")
                continue

            data = request_with_retry("POST", url, json=query)
            put_json(s3, f"{config.RAW_PREFIX}/table={group}/year={year}/data.json", data)
            time.sleep(1) # be polite to a public server

    print("Ingest complete.")



if __name__ == "__main__":
    main()