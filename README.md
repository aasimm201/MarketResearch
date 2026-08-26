# MarketResearch

20 years of free daily historical futures data (continuous front-month contracts via Yahoo Finance), for trading/market research.

## Instruments

| Name | Ticker | Exchange |
|---|---|---|
| Crude Oil | CL=F | NYMEX |
| Gold | GC=F | COMEX |
| S&P 500 | ES=F | CME |
| Nasdaq 100 | NQ=F | CME |
| T-Bonds (30Y) | ZB=F | CBOT |
| Silver | SI=F | COMEX |
| Wheat | ZW=F | CBOT |
| Corn | ZC=F | CBOT |
| Soybean | ZS=F | CBOT |
| Sugar | SB=F | ICE |
| Coffee | KC=F | ICE |
| Cocoa | CC=F | ICE |
| Feeder Cattle | GF=F | CME |
| Rice | ZR=F | CBOT |

## Setup

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install yfinance pandas
```

## Usage

```
python download_futures_data.py
```

Writes one CSV per instrument to `data/` (Date, Close, High, Low, Open, Volume).

## Note on continuous contracts

These are Yahoo Finance's continuous front-month series, built by stitching together expiring contracts across rolls. Depth and roll methodology vary by contract — check each CSV's date range rather than assuming uniform 20-year coverage across all instruments.
