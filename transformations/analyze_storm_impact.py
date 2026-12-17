
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

weather_file = BASE / "data/gold/noaa/daily_weather.csv"
complaints_file = BASE / "data/gold/nyc311/monthly_complaints.csv"
output_file = BASE / "data/gold/storm_impact_analysis.csv"

weather = pd.read_csv(weather_file)
complaints = pd.read_csv(complaints_file)

weather["date"] = pd.to_datetime(weather["date"])

# Use the same period as the complaint dataset
start_date = pd.to_datetime(complaints["month"].min())

weather = weather[weather["date"] >= start_date]

# Calculate monthly weather indicators
weather["month"] = weather["date"].dt.to_period("M").astype(str)

weather_monthly = weather.groupby("month").agg(
    average_rainfall=("PRCP", "mean"),
    total_rainfall=("PRCP", "sum"),
    average_snowfall=("SNOW", "mean"),
    average_max_temp=("TMAX", "mean"),
    average_min_temp=("TMIN", "mean")
).reset_index()

# Join complaints with weather
impact = complaints.merge(
    weather_monthly,
    on="month",
    how="inner"
)

impact.to_csv(output_file, index=False)

print("Storm impact analysis completed!")
print("Matched months:", len(impact))
print(impact.head(10))
print("Saved to:", output_file)
