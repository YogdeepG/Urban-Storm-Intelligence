
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "bronze" / "nyc311" / "nyc311_1m.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "silver" / "nyc311"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "nyc311_cleaned.csv"

print("Starting NYC 311 Silver Layer Transformation...")

# 1. Load Bronze data
df = pd.read_csv(INPUT_FILE, dtype={"unique_key": "string"})

print("Original records:", len(df))

# 2. Remove duplicate complaint IDs
df = df.drop_duplicates(subset=["unique_key"])

# 3. Convert date columns
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df["closed_date"] = pd.to_datetime(
    df["closed_date"], errors="coerce"
)

# 4. Remove records without a valid creation date or ID
df = df.dropna(subset=["unique_key", "created_date"])

# 5. Standardise text columns
text_columns = [
    "complaint_type",
    "descriptor",
    "agency",
    "borough"
]

for column in text_columns:
    df[column] = df[column].str.strip()

# 6. Standardise borough names
df["borough"] = df["borough"].str.upper()

# 7. Convert coordinates to numeric
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

# 8. Remove invalid geographical coordinates
invalid_coordinates = (
    df["latitude"].notna()
    & ~df["latitude"].between(-90, 90)
) | (
    df["longitude"].notna()
    & ~df["longitude"].between(-180, 180)
)

df.loc[invalid_coordinates, ["latitude", "longitude"]] = pd.NA

# 9. Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

# 10. Transformation summary
print("\nSILVER LAYER COMPLETED")
print("------------------------------")
print("Records after cleaning:", len(df))
print("Missing values:")
print(df.isnull().sum())
print("\nSaved file:", OUTPUT_FILE)
