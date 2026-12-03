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
