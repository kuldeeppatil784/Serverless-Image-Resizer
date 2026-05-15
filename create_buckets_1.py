import boto3
import random

s3 = boto3.client("s3")
region = "ap-south-1"

n = str(random.randint(1000,9999))

source_bucket = "img-source-" + n
dest_bucket = "img-resized-" + n

for bucket in [source_bucket, dest_bucket]:
    s3.create_bucket(
        Bucket=bucket,
        CreateBucketConfiguration={
            "LocationConstraint": region
        }
    )

print("Source Bucket :", source_bucket)
print("Resized Bucket:", dest_bucket)