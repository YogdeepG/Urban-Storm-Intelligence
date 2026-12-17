
import csv
import time
from pathlib import Path

import requests

# Project folders
PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "data" / "bronze" / "nyc311"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "nyc311_1m.csv"

# Official NYC Open Data API
API_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

# Download settings
TARGET_RECORDS = 1_000_000
BATCH_SIZE = 50_000

FIELDS = [
    "unique_key",
    "created_date",
    "closed_date",
    "complaint_type",
    "descriptor",
    "agency",
    "borough",
    "incident_zip",
    "latitude",
    "longitude"
]


def count_existing_records():

    if not OUTPUT_FILE.exists() or OUTPUT_FILE.stat().st_size == 0:
        return 0

    with open(OUTPUT_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return sum(1 for row in reader)


def download_data():

    total_downloaded = count_existing_records()

    print("Starting NYC 311 data download...")
    print(f"Existing records: {total_downloaded:,}")

    if total_downloaded >= TARGET_RECORDS:
        print("Target already reached!")
        return

    file_exists = OUTPUT_FILE.exists() and OUTPUT_FILE.stat().st_size > 0

    with requests.Session() as session:

        with open(
            OUTPUT_FILE,
            "a" if file_exists else "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(file, fieldnames=FIELDS)

            if not file_exists:
                writer.writeheader()
                file.flush()

            while total_downloaded < TARGET_RECORDS:

                params = {
                    "$select": ",".join(FIELDS),
                    "$order": "unique_key ASC",
                    "$limit": BATCH_SIZE,
                    "$offset": total_downloaded
                }

                records = None

                for attempt in range(5):

                    try:
                        response = session.get(
                            API_URL,
                            params=params,
                            timeout=120
                        )

                        response.raise_for_status()
                        records = response.json()
                        break

                    except (requests.RequestException, ValueError) as error:

                        print(f"Connection error: {error}")
                        print(f"Retrying ({attempt + 1}/5)...")

                        time.sleep(2 ** (attempt + 1))

                if records is None:
                    print("Download stopped after 5 failed attempts.")
                    print("Your downloaded data has been preserved.")
                    return

                if not records:
                    break

                writer.writerows(records)
                file.flush()

                total_downloaded += len(records)

                print(
                    f"Downloaded {total_downloaded:,} "
                    f"of {TARGET_RECORDS:,} records"
                )

                time.sleep(0.2)

    print("\nDownload completed!")
    print("Total records:", total_downloaded)
    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    download_data()
