"""
Pulls the Calgary Traffic Incidents data and saves the raw JSON.

- Raw files are timestamped and opened with mode 'x' so a pull is never overwritten.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import requests

BASE_URL = "https://data.calgary.ca/resource/35ra-9556.json"
PAGE_SIZE = 10_000
TEST_RAW_DATA_DIR = Path("data/test_raw")
RAW_DATA_DIR = Path("data/raw")

def fetch(offset: int = 0, limit: int = PAGE_SIZE, url: str = BASE_URL) -> list[dict]:
    # These params are tentative parameters for the API. In the future, queries may not support them, 
    # they may be renamed, or they may be removed entirely. 
    # If that happens, this function will need to be updated.
    params = {
        "$limit": limit,
        "$offset": offset,
        "$order": "start_dt_utc, id"
    }
    try:
        resp = requests.get(url, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        return data
    except requests.exceptions.RequestException as err:
        print(f"Error: {err}")
        raise

def fetch_all(offset_amt = 0, url: str = BASE_URL) -> list[dict]:
    rows: list[dict] = []
    offset = offset_amt
    while True:
        page = fetch(offset, url=url)
        rows.extend(page)
        if len(page) < PAGE_SIZE:  # when do you know you've reached the last page?
            break
        offset += PAGE_SIZE
    return rows

def save_raw(rows: list[dict], raw_dir: Path = RAW_DATA_DIR, filename: str = "unnamed_file") -> Path:
    raw_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = raw_dir / f"{filename}_{stamp}.json"
    with path.open(mode="x", encoding="utf-8") as f:
            json.dump(rows, f, indent=2)
    return path

def main() -> None:
    out_filename = 'test_out_file'
    rows = fetch_all(url=BASE_URL)
    path = save_raw(rows, TEST_RAW_DATA_DIR, filename=out_filename)
    print(f"Saved {len(rows):,} rows to {path}")


if __name__ == "__main__":
    main()