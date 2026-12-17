
import os
from pathlib import Path
from minio import Minio
from dotenv import load_dotenv
from urllib.parse import urlparse

BASE = Path(__file__).resolve().parents[1]
load_dotenv(BASE / ".env")

endpoint = urlparse(os.getenv("S3_ENDPOINT")).netloc

client = Minio(
    endpoint,
    access_key=os.getenv("S3_ACCESS_KEY"),
    secret_key=os.getenv("S3_SECRET_KEY"),
    secure=False
)

bucket = os.getenv("S3_BUCKET")
file_path = BASE / "data/silver/noaa/nyc_weather.csv"
object_name = "silver/noaa/nyc_weather.csv"

client.fput_object(
    bucket,
    object_name,
    str(file_path)
)

print("NOAA weather data uploaded successfully!")
print("Bucket:", bucket)
print("Object:", object_name)
