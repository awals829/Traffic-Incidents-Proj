"""
Pulls the Calgary Traffic Incidents data and saves the raw JSON.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import requests

BASE_URL = "https://data.calgary.ca/resource/35ra-9556.json"
PAGE_SIZE = 10_000
RAW_DIR = Path("data/raw")

def fetch(offset: int = 0, limit: int = PAGE_SIZE, url='') -> list[dict]:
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

def fetch_all(offset_amt = 0, url: str = '') -> list[dict]:
    rows: list[dict] = []
    offset = offset_amt
    while True:
        page = fetch(offset, url=url)
        rows.extend(page)
        if len(page) < PAGE_SIZE:  # when do you know you've reached the last page?
            break
        offset += PAGE_SIZE
    return rows

def save_raw(rows: list[dict], raw_dir: Path = RAW_DIR, filename: str = "") -> Path:
    raw_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = raw_dir / f"{filename}_{stamp}.json"
    with path.open(mode="x", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    return path

def main() -> None:
    rows = fetch_all(url="https://data.calgary.ca/api/v3/views/g2n2-qnvh/query.json")
    path = save_raw(rows, Path('src/test_raw'), filename='quadrants_test.json')
    print(f"Saved {len(rows):,} rows to {path}")


if __name__ == "__main__":
    main()