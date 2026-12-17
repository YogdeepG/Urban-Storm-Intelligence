
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
NOAA_DIR = BASE / "data/bronze/noaa"
STATIONS_FILE = NOAA_DIR / "selected_stations.txt"
SOURCE_DIR = NOAA_DIR / "ghcnd_all"
OUTPUT_DIR = BASE / "data/silver/noaa"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

stations = {
    line.strip()
    for line in STATIONS_FILE.read_text().splitlines()
    if line.strip()
}

elements = {"PRCP", "SNOW", "SNWD", "TMAX", "TMIN"}

output_file = OUTPUT_DIR / "nyc_weather.csv"
count = 0

with output_file.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "station_id", "date", "element", "value", "measurement_flag"
    ])

    for station_id in stations:
        path = SOURCE_DIR / f"{station_id}.dly"

        if not path.exists():
            print(f"Missing station file: {station_id}")
            continue

        with path.open() as source:
            for line in source:
                element = line[17:21]

                if element not in elements:
                    continue

                year = int(line[11:15])
                month = int(line[15:17])

                for day in range(1, 32):
                    pos = 21 + (day - 1) * 8
                    value = line[pos:pos + 5]
                    measurement_flag = line[pos + 6]

                    if value.strip() in {"-9999", ""}:
                        continue

                    writer.writerow([
                        station_id,
                        f"{year}-{month:02d}-{day:02d}",
                        element,
                        int(value),
                        measurement_flag
                    ])
                    count += 1

print(f"NOAA processing complete!")
print(f"Weather observations: {count:,}")
print(f"Saved to: {output_file}")
