
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data/silver/nyc311/nyc311_cleaned.csv"
output_dir = BASE_DIR / "data/gold/nyc311"

output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file, low_memory=False)

# Select complaints related to street obstructions
keywords = [
    "BLOCKED DRIVEWAY",
    "FALLEN TREE",
    "STREET CONDITION",
    "OBSTRUCTION",
    "DEBRIS",
    "BLOCKED SIDEWALK"
]

complaint_text = (
    df["complaint_type"].fillna("").str.upper()
    + " "
    + df["descriptor"].fillna("").str.upper()
)

obstructions = df[complaint_text.apply(
    lambda text: any(keyword in text for keyword in keywords)
)].copy()

# Count complaints by borough
borough_summary = (
    obstructions.groupby("borough")
    .size()
    .reset_index(name="obstruction_complaints")
    .sort_values("obstruction_complaints", ascending=False)
)

# Count complaints by type
type_summary = (
    obstructions.groupby("complaint_type")
    .size()
    .reset_index(name="complaint_count")
    .sort_values("complaint_count", ascending=False)
)

borough_summary.to_csv(
    output_dir / "obstructions_by_borough.csv", index=False
)

type_summary.to_csv(
    output_dir / "obstruction_types.csv", index=False
)

print("Obstruction analysis completed!")
print("Total obstruction complaints:", len(obstructions))
print("\nComplaints by borough:")
print(borough_summary)
print("\nFiles saved to:", output_dir)
