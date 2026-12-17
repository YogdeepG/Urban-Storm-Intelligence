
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

files = [
    "obstructions_by_borough.csv",
    "obstruction_types.csv"
]

for filename in files:
    file_path = BASE_DIR / "data" / "gold" / "nyc311" / filename
    object_name = f"gold/nyc311/{filename}"

    client.fput_object(bucket, object_name, str(file_path))
    print("Uploaded:", object_name)

print("All obstruction files uploaded successfully!")
