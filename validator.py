import pandas as pd
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

path = BASE_DIR / "processed"


def get_csv_files(folder_path): 
    csv_files = sorted(
        [f for f in os.listdir(folder_path) if f.lower().endswith(".csv")]
    ) 
    return csv_files

files = get_csv_files(path)

# ─────────────────────────────
# Show available files
# ─────────────────────────────
print("Available CSV files:\n")

for i, file in enumerate(files, start=1):
    print(f"{i}. {file}")

# ─────────────────────────────
# User file selection
# ─────────────────────────────
choice = int(input("\nChoose CSV file index: "))

if not (0 < choice <= len(files)):
    raise ValueError("Invalid file choice.")

# ─────────────────────────────
# Load CSV
# ─────────────────────────────
target_csv = os.path.join(path, files[choice - 1])

df = pd.read_csv(target_csv)

# ─────────────────────────────
# Datetime handling
# ─────────────────────────────
df["Datetime"] = pd.to_datetime(df["Datetime"])
df = df.set_index("Datetime")
df = df.sort_index()

# ─────────────────────────────
#data inspection & validation
# ─────────────────────────────

def validate(df):
    if df.isnull().values.any():
        print("Warning: Data contains NaNs.")

    if df.index.has_duplicates:
        raise ValueError("Duplicate timestamps detected.")

    if not df.index.is_monotonic_increasing:
        raise ValueError("Dates not sorted properly.")

    print("Data validation passed.")
    
validate(df)    
