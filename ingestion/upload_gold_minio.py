
import os
from pathlib import Path

from dotenv import load_dotenv
from minio import Minio

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

endpoint = os.getenv("S3_ENDPOINT")
endpoint = endpoint.replace("http://", "").replace("https://", "")

client = Minio(
    endpoint,
    access_key=os.getenv("S3_ACCESS_KEY"),
    secret_key=os.getenv("S3_SECRET_KEY"),
    secure=False
)

bucket = os.getenv("S3_BUCKET")

files = [
    "daily_weather.csv",
    "monthly_weather.csv",
    "precipitation_summary.csv"
]

for filename in files:
    file_path = BASE_DIR / "data" / "gold" / "noaa" / filename
    object_name = f"gold/noaa/{filename}"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    client.fput_object(
        bucket,
        object_name,
        str(file_path)
    )

    print(f"Uploaded: {object_name}")

print("\nAll NOAA Gold files uploaded successfully!")
