
import boto3
from botocore.config import Config

try:
    s3 = boto3.client(
        "s3",
        endpoint_url="http://localhost:9000",
        aws_access_key_id="urban_admin",
        aws_secret_access_key="urban_minio_password",
        region_name="us-east-1",
        config=Config(
            signature_version="s3v4",
            s3={"addressing_style": "path"}
        )
    )

    print("SUCCESS! Connected to Silo.")

    buckets = s3.list_buckets()

    print("Available buckets:")

    for bucket in buckets["Buckets"]:
        print("-", bucket["Name"])

except Exception as error:
    print("Connection failed:", error)
