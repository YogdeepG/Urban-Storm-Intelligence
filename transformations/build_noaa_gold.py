
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

input_file = BASE / "data/silver/noaa/nyc_weather.csv"
output_dir = BASE / "data/gold/noaa"
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)

df["date"] = pd.to_datetime(df["date"])

# Convert NOAA measurements into correct units
df["value"] = df["value"].astype(float)

df.loc[df["element"] == "PRCP", "value"] /= 10
df.loc[df["element"].isin(["TMAX", "TMIN"]), "value"] /= 10

# Daily weather summary
daily = df.pivot_table(
    index=["date", "station_id"],
    columns="element",
    values="value",
    aggfunc="mean"
).reset_index()

daily.to_csv(output_dir / "daily_weather.csv", index=False)

# Monthly weather summary
df["month"] = df["date"].dt.to_period("M").astype(str)

monthly = df.groupby(
    ["month", "element"]
)["value"].agg(
    total="sum",
    average="mean",
    minimum="min",
    maximum="max"
).reset_index()

monthly.to_csv(output_dir / "monthly_weather.csv", index=False)

# Precipitation records
precipitation = df[
    df["element"].isin(["PRCP", "SNOW", "SNWD"])
].copy()

precipitation.to_csv(
    output_dir / "precipitation_summary.csv",
    index=False
)

print("NOAA Gold layer completed!")
print("Daily records:", len(daily))
print("Monthly records:", len(monthly))
print("Files saved to:", output_dir)
