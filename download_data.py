import pandas as pd
import yfinance as yf
import os
from pathlib import Path


def search_and_rank(df, keyword, limit=10):
    keyword = keyword.lower()
    results = []

    for _, row in df.iterrows():
        name = row["name"].lower()
        symbol = row["symbol"].lower()
        score = 0

        if name.startswith(keyword):
            score += 3
        elif keyword in name:
            score += 2

        if symbol.startswith(keyword):
            score += 2
        elif keyword in symbol:
            score += 1

        if score > 0:
            results.append((score, row))

    results.sort(key=lambda x: x[0], reverse=True)
    return [row for _, row in results[:limit]]


output_dir = "raw_data"
os.makedirs(output_dir, exist_ok=True)

def greet_user():
 print("hello user!! welcome to historical stock data downloader")
 print("choose your universe of stocks:")
 
greet_user()

UNIVERSES = {
    "1": ("NIFTY 50", "symbol_csv/nifty50.csv"),
    "2": ("BANKNIFTY", "symbol_csv/banknifty.csv"),
    "3": ("FINNIFTY", "symbol_csv/finnifty.csv"),
    "4": ("SENSEX", "symbol_csv/sensex.csv"),
    "5": ("NIFTY IT", "symbol_csv/nifty_it.csv"),
}

while True:
    print("\nChoose stock universe:")
    print("1. NIFTY 50")
    print("2. BANKNIFTY")
    print("3. FINNIFTY")
    print("4. SENSEX")
    print("5. NIFTY IT")

    universe_choice = input("Enter choice (1–5): ").strip()

    if universe_choice in UNIVERSES:
        universe_name, csv_path = UNIVERSES[universe_choice]
        break
    else:
        print("❌ Invalid choice. Try again.")

df = pd.read_csv(csv_path)

print(f"\n✅ Loaded {universe_name}")
print(f"Total stocks: {len(df)}")


while True:
    print("How do you want to choose a stock?")
    print("1. Select from list")
    print("2. Search by name")

    mode = input("Enter choice (1 or 2): ").strip()

    # -------- OPTION 1: SELECT FROM LIST --------
    if mode == "1":
     print(f"\n{universe_name} Stocks:\n")

     for idx, row in enumerate(df.itertuples(), start=1):
        print(f"{idx}. {row.name}")

     try:
        choice = int(input("\nEnter stock number: "))
        if 1 <= choice <= len(df):
            selected = df.iloc[choice - 1]
            break
        else:
            print("❌ Invalid number. Try again.\n")
     except ValueError:
        print("❌ Please enter a valid number.\n")


    # -------- OPTION 2: SEARCH BY NAME --------
    elif mode == "2":
     keyword = input("\nEnter part of stock name or symbol to search: ").strip()

     ranked_results = search_and_rank(df, keyword, limit=10)

     if not ranked_results:
        print("❌ No matching stocks found. Try again.\n")
        continue

     print("\nSearch Results (ranked):\n")
     for idx, row in enumerate(ranked_results, start=1):
        print(f"{idx}. {row['name']} ({row['symbol']})")

     try:
        choice = int(input("\nEnter stock number from results: "))
        if 1 <= choice <= len(ranked_results):
            selected = ranked_results[choice - 1]
            break
        else:
            print("❌ Invalid number. Try again.\n")
     except ValueError:
        print("❌ Please enter a valid number.\n")

ticker = selected["symbol"]

def fetch_yearly_data(ticker):
    
    interval = "1d"
    print("note: the data is downloaded on a yearly basis")
    print(" downloading data for ", ticker, "interval is ", interval)
    
    while True:
     try:
        year = int(input("Select start year: "))
        break
     except ValueError:
        print("Enter a valid year.")
    
    start_date = f"{year}-01-01"
    end_date = f"{year}-12-31"
    
    data = yf.download(
        ticker,
        interval=interval,
        start=start_date,
        end=end_date,
        progress=False
    )
    
    print("data downloaded for the year ", year)
    return data
    

data = fetch_yearly_data(ticker)

#saving the output csv:

def save_data(data):
    
 BASE_DIR = Path(__file__).resolve().parent

 output_dir = BASE_DIR / "raw_data"
 output_dir.mkdir(exist_ok=True)

 symbol = selected["symbol"]
 interval = "1d"


 filename = f"{symbol.replace('.', '_')}_{interval}.csv"
 file_path = output_dir / filename

 if data.empty: # type: ignore
    print("❌ No data returned. Nothing saved.")
 else:
    data.to_csv(file_path) # type: ignore
    print(f"✅ Saved to: {file_path}")

save_data(data)



