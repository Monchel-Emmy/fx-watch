"""FX Watch command-line collector and scheduled report runner."""

import argparse
from pathlib import Path

from dotenv import load_dotenv

from src.bnr_scraper import fetch_bnr_rates
from src.data_storage import save_history
from src.email_reports import send_error_report, send_report

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent
CSV_PATH = PROJECT_ROOT / "data" / "exchange_rates.csv"


def run_collection(send_email: bool = False) -> Path:
    try:
        rows = fetch_bnr_rates()
        save_history(rows, CSV_PATH)
        print(f"Collected {len(rows)} rows into {CSV_PATH}")

        if send_email:
            report_date = send_report(CSV_PATH)
            print(f"Sent FX Watch report for {report_date}")
        return CSV_PATH
    except Exception as exc:
        if send_email:
            try:
                send_error_report(exc)
            except Exception:
                pass
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Collect FX Watch rates and optionally email them")
    parser.add_argument("--send-email", action="store_true", help="send today's report after collection")
    args = parser.parse_args()
    run_collection(send_email=args.send_email)
