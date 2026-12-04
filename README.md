# FX Watch

FX Watch is a Python and Streamlit application for collecting, storing, and visualising National Bank of Rwanda (BNR) exchange rates.

## Features

- Collects buying, average, and selling rates for USD, EUR, GBP, KES, UGX, TZS, ZAR, and CNY
- Stores historical rates in CSV format
- Calculates daily percentage changes
- Displays latest rates and 30-day charts in a web dashboard

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Collect exchange-rate data

```bash
python main.py
```

## Run the dashboard

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Configure email reports

1. Copy `.env.example` to `.env`.
2. Use a Gmail App Password for `SMTP_PASSWORD`.
3. Set `EMAIL_TO` to the finance officer's address.
4. Open the dashboard and click **Email Tester** to send a test report.

You can also test chart and email generation from the terminal:

```bash
python main.py --send-email
```

The email contains today's exchange-rate table and an attached 30-day PNG chart for USD, EUR, and KES.

## Schedule weekday reports

At 10:30 Kigali time on Monday-Friday:

```bash
crontab -e
```

Add the line from `cron.example`, replacing the placeholder absolute paths. The script automatically skips weekends. Make sure the virtual environment exists at `venv/`.

## Project structure

```text
fx-watch/
├── app.py
├── main.py
├── requirements.txt
├── data/
├── outputs/
└── src/
    ├── bnr_scraper.py
    └── data_storage.py
```
