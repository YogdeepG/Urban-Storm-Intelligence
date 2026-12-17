
import pandas as pd
from pathlib import Path

# Locate the project and dataset
PROJECT_ROOT = Path(__file__).resolve().parents[1]

FILE_PATH = (
    PROJECT_ROOT
    / "data"
    / "bronze"
    / "nyc311"
    / "nyc311_1m.csv"
)

print("=" * 50)
print("NYC 311 DATA QUALITY VALIDATION")
print("=" * 50)

# Check whether file exists
if not FILE_PATH.exists():
    raise FileNotFoundError(f"Dataset not found: {FILE_PATH}")

# Read dataset
df = pd.read_csv(FILE_PATH, dtype={"unique_key": "string"})

# 1. Total records
print("\n1. TOTAL RECORDS")
print("Records:", len(df))

# 2. Columns
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 3. Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum())

# 4. Duplicate IDs
print("\n4. DUPLICATE COMPLAINT IDs")
print("Duplicates:", df["unique_key"].duplicated().sum())

# 5. Duplicate rows
print("\n5. DUPLICATE ROWS")
print("Duplicate rows:", df.duplicated().sum())

# 6. Date validation
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df["closed_date"] = pd.to_datetime(
    df["closed_date"], errors="coerce"
)

print("\n6. INVALID DATES")
print("Invalid creation dates:", df["created_date"].isna().sum())

# 7. Invalid coordinates
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

invalid_coordinates = (
    df["latitude"].notna()
    & ~df["latitude"].between(-90, 90)
) | (
    df["longitude"].notna()
    & ~df["longitude"].between(-180, 180)
)

print("\n7. INVALID COORDINATES")
print("Invalid coordinate rows:", invalid_coordinates.sum())

# 8. Complaint categories
print("\n8. TOP 10 COMPLAINT TYPES")
print(df["complaint_type"].value_counts().head(10))

print("\n" + "=" * 50)
print("VALIDATION COMPLETED")
print("=" * 50)
