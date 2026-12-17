
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "silver"
    / "nyc311"
    / "nyc311_cleaned.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "data"
    / "gold"
    / "nyc311"
)

# Create output directory if it does not exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 50)
print("NYC 311 GOLD LAYER TRANSFORMATION")
print("=" * 50)

# ==========================================
# 2. LOAD SILVER DATA
# ==========================================

print("\nLoading Silver dataset...")

df = pd.read_csv(INPUT_FILE)

print("Total records loaded:", len(df))

# ==========================================
# 3. DATA PREPARATION
# ==========================================

df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df["closed_date"] = pd.to_datetime(
    df["closed_date"], errors="coerce"
)

# Calculate complaint resolution time
df["resolution_hours"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

# Exclude negative resolution times
df.loc[
    df["resolution_hours"] < 0,
    "resolution_hours"
] = pd.NA

# Create monthly grouping column
df["month"] = (
    df["created_date"].dt.to_period("M").astype(str)
)

# ==========================================
# 4. COMPLAINTS BY BOROUGH
# ==========================================

borough_summary = (
    df.groupby("borough")
    .size()
    .reset_index(name="complaint_count")
    .sort_values("complaint_count", ascending=False)
)

borough_summary.to_csv(
    OUTPUT_DIR / "complaints_by_borough.csv",
    index=False
)

print("Created: complaints_by_borough.csv")

# ==========================================
# 5. COMPLAINTS BY TYPE
# ==========================================

type_summary = (
    df.groupby("complaint_type")
    .size()
    .reset_index(name="complaint_count")
    .sort_values("complaint_count", ascending=False)
)

type_summary.to_csv(
    OUTPUT_DIR / "complaints_by_type.csv",
    index=False
)

print("Created: complaints_by_type.csv")

# ==========================================
# 6. MONTHLY COMPLAINT TRENDS
# ==========================================

monthly_summary = (
    df.groupby("month")
    .size()
    .reset_index(name="complaint_count")
    .sort_values("month")
)

monthly_summary.to_csv(
    OUTPUT_DIR / "monthly_complaints.csv",
    index=False
)

print("Created: monthly_complaints.csv")

# ==========================================
# 7. COMPLAINTS BY AGENCY
# ==========================================

agency_summary = (
    df.groupby("agency")
    .size()
    .reset_index(name="complaint_count")
    .sort_values("complaint_count", ascending=False)
)

agency_summary.to_csv(
    OUTPUT_DIR / "complaints_by_agency.csv",
    index=False
)

print("Created: complaints_by_agency.csv")

# ==========================================
# 8. AVERAGE RESOLUTION TIME
# ==========================================

resolution_summary = (
    df.groupby("complaint_type")["resolution_hours"]
    .mean()
    .reset_index(name="average_resolution_hours")
    .sort_values("average_resolution_hours", ascending=False)
)

resolution_summary.to_csv(
    OUTPUT_DIR / "average_resolution_time.csv",
    index=False
)

print("Created: average_resolution_time.csv")

# ==========================================
# 9. FINAL SUMMARY
# ==========================================

print("\n" + "=" * 50)
print("GOLD LAYER COMPLETED SUCCESSFULLY")
print("=" * 50)

print("Total Silver records:", len(df))
print("Gold files created: 5")
print("Output directory:", OUTPUT_DIR)

print("\nAll analytical datasets have been saved.")
