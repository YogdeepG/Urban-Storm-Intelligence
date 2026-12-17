
import os
from pathlib import Path
from dotenv import load_dotenv
from minio import Minio

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

endpoint = os.getenv("S3_ENDPOINT").replace("http://", "").replace("https://", "")

client = Minio(
    endpoint,
    access_key=os.getenv("S3_ACCESS_KEY"),
    secret_key=os.getenv("S3_SECRET_KEY"),
    secure=False
)

bucket = os.getenv("S3_BUCKET")

file_path = BASE_DIR / "data" / "gold" / "storm_impact_analysis.csv"
object_name = "gold/storm_impact_analysis.csv"

client.fput_object(
    bucket,
    object_name,
    str(file_path)
)

print("Storm impact analysis uploaded successfully!")
print("Object:", object_name)
