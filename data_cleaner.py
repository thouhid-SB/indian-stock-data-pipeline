import pandas as pd
from pathlib import Path
import os

# ─────────────────────────────
# Base paths
# ─────────────────────────────
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "raw_data"
OUTPUT_DIR = BASE_DIR / "processed"

OUTPUT_DIR.mkdir(exist_ok=True)

# ─────────────────────────────
# Get CSV files
# ─────────────────────────────

def get_csv_files(folder_path): 
    csv_files = sorted(
        [f for f in os.listdir(folder_path) if f.lower().endswith(".csv")]
    ) 
    return csv_files

files = get_csv_files(DATA_DIR)

# ─────────────────────────────
# Show available files
# ─────────────────────────────
print("\nAvailable CSV files:\n")

for idx, file in enumerate(files, start=1):
    print(f"{idx}. {file}")

# ─────────────────────────────
# Validate user input
# ─────────────────────────────
while True:
    try:
        choice = int(input("\nChoose CSV file index: "))

        if 1 <= choice <= len(files):
            target_csv = files[choice - 1]
            print(f"\n✅ Selected: {target_csv}")
            break

        else:
            print("❌ Invalid choice. Try again.")

    except ValueError:
        print("❌ Please enter a valid number.")



# ─────────────────────────────
# Load CSV
# ─────────────────────────────
csv_path = DATA_DIR / target_csv

df = pd.read_csv(csv_path)

# ─────────────────────────────
# Clean malformed Yahoo Finance headers
# ─────────────────────────────
df = df.drop([0, 1]).reset_index(drop=True)

# Rename first column to Date
df = df.rename(columns={"Price": "Date"})

# ─────────────────────────────
# Set datetime index
# ─────────────────────────────
df = df.set_index("Date")

df.index = pd.to_datetime(df.index)

df.index.name = "Datetime"

df = df.sort_index()

# ─────────────────────────────
# Convert numeric columns
# ─────────────────────────────
num_cols = ["Open", "High", "Low", "Close", "Volume"]

df[num_cols] = df[num_cols].apply(
    pd.to_numeric,
    errors="coerce"
)

# ─────────────────────────────
# Save processed CSV
# ─────────────────────────────
symbol = Path(target_csv).stem

filename = f"{symbol}_processed.csv"

file_path = OUTPUT_DIR / filename

if df.empty:
    print("❌ DataFrame is empty. Nothing saved.")

else:
    df.to_csv(file_path)
    print(f"\n✅ Processed file saved to:\n{file_path}")

