# Stock Data Pipeline

A beginner Python project for downloading, cleaning, and validating historical stock market data using Yahoo Finance.

This project was created mainly to prepare stock market datasets for future projects such as:
- data visualization
- backtesting systems
- analytics tools
- trading dashboards

The project was developed with the help of AI as part of the learning and development process.

---

# Supported Stock Universes

Currently supported Indian market universes:

- NIFTY 50
- BANKNIFTY
- FINNIFTY
- NIFTY IT
- SENSEX

---

# Project Workflow

The project is divided into 3 separate scripts:

## 1. `download_data.py`

Downloads historical stock data using `yfinance`.

Features:
- select stocks from list
- search stocks by company name or symbol
- yearly historical data download
- CSV export support

Current default interval:
```python
1d
```

The interval can be changed manually inside the program to any interval supported by Yahoo Finance.

The project currently focuses mainly on daily timeframe data because long-term market analysis is commonly performed using daily charts.

---

## 2. `data_cleaner.py`

Processes and cleans downloaded raw CSV files.

Functions:
- removes malformed Yahoo Finance rows
- formats datetime index
- converts numeric columns
- exports processed CSV files

---

## 3. `validator.py`

Validates processed datasets.

Checks:
- missing values
- duplicate timestamps
- chronological ordering of dates

---

# Project Structure

```text
STOCK/
│
├── raw_data/
├── processed/
├── symbol_csv/
│
├── download_data.py
├── data_cleaner.py
├── validator.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment (PowerShell):

```powershell
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .\.venv\Scripts\Activate.ps1)
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Usage

Run scripts sequentially:

## Step 1 — Download data

```bash
python download_data.py
```

## Step 2 — Clean downloaded data

```bash
python data_cleaner.py
```

## Step 3 — Validate processed data

```bash
python validator.py
```

---

# Technologies Used

- Python
- Pandas
- yfinance

---

# Future Improvements

Planned improvements for future versions:

- add `__main__` structure to all scripts
- connect all scripts into one unified pipeline
- automatic duplicate download detection
- improved error handling
- interval selection from user input
- better modularization and code cleanup

---

# Disclaimer

This is a beginner learning project created for educational and portfolio purposes.