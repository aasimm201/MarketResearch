"""
Downloads 20 years of daily historical futures data (free, via Yahoo
Finance continuous front-month contracts) for the instruments requested.

Note on continuous contracts: Yahoo's `=F` tickers are continuous series
stitched together across contract rolls. Depth of history and roll
methodology vary by contract — check each CSV's earliest date rather than
assuming all 14 go back the full 20 years (thinly-traded contracts like
Rice or Feeder Cattle often have shorter/gappier histories than Crude Oil
or Gold).

Usage:
    .venv\\Scripts\\python.exe download_futures_data.py
"""

from pathlib import Path
from datetime import date, timedelta

import pandas as pd
import yfinance as yf

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)

START = (date.today() - timedelta(days=365 * 20)).isoformat()
END = date.today().isoformat()

# name -> Yahoo Finance continuous futures ticker
INSTRUMENTS = {
    "crude_oil":     "CL=F",   # NYMEX WTI Crude
    "gold":          "GC=F",   # COMEX Gold
    "sp500":         "ES=F",   # CME E-mini S&P 500
    "nasdaq":        "NQ=F",   # CME E-mini Nasdaq 100
    "t_bonds":       "ZB=F",   # CBOT 30-Year US Treasury Bond
    "silver":        "SI=F",   # COMEX Silver
    "wheat":         "ZW=F",   # CBOT Wheat
    "corn":          "ZC=F",   # CBOT Corn
    "soybean":       "ZS=F",   # CBOT Soybeans
    "sugar":         "SB=F",   # ICE Sugar No. 11
    "coffee":        "KC=F",   # ICE Coffee C
    "cocoa":         "CC=F",   # ICE Cocoa
    "feeder_cattle": "GF=F",   # CME Feeder Cattle
    "rice":          "ZR=F",   # CBOT Rough Rice
}


def main():
    print(f"Downloading daily data from {START} to {END}\n")
    results = []
    for name, ticker in INSTRUMENTS.items():
        df = yf.download(ticker, start=START, end=END, interval="1d", progress=False)
        if df.empty:
            print(f"  {name:15s} ({ticker}): NO DATA RETURNED")
            results.append((name, ticker, 0, None, None))
            continue
        if isinstance(df.columns, pd.MultiIndex):
            # yfinance returns a (field, ticker) MultiIndex even for a single
            # ticker — flatten to plain OHLCV columns so any basic CSV reader
            # (Excel, plain pandas.read_csv) can use the file without special
            # multi-header handling.
            df.columns = df.columns.get_level_values(0)
        out_path = DATA_DIR / f"{name}.csv"
        df.to_csv(out_path)
        first_date = df.index.min().date()
        last_date = df.index.max().date()
        print(f"  {name:15s} ({ticker}): {len(df):5d} rows, {first_date} -> {last_date}")
        results.append((name, ticker, len(df), first_date, last_date))

    print("\nDone. CSVs written to:", DATA_DIR)


if __name__ == "__main__":
    main()
