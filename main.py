"""FX Watch command-line collector."""

from pathlib import Path

from src.bnr_scraper import fetch_bnr_rates
from src.data_storage import save_history

PROJECT_ROOT = Path(__file__).resolve().parent
CSV_PATH = PROJECT_ROOT / "data" / "exchange_rates.csv"


def run_collection() -> Path:
    rows = fetch_bnr_rates()
    save_history(rows, CSV_PATH)
    print(f"Collected {len(rows)} rows into {CSV_PATH}")
    return CSV_PATH


if __name__ == "__main__":
    run_collection()
