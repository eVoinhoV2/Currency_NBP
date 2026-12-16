import json
from pathlib import Path

import requests


NBP_TABLE_C_URL = "https://api.nbp.pl/api/exchangerates/tables/C/"
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"


def fetch_request(timeout=30):
    response = requests.get(NBP_TABLE_C_URL, timeout=timeout)
    response.raise_for_status()
    return response


def get_data_into_json():
    response = fetch_request()
    response_json = response.json()

    effective_date = response_json[0]["effectiveDate"]
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_DIR / f"{effective_date}.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(response_json, file, ensure_ascii=False, indent=2)

    return output_path


