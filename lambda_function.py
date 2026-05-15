import boto3

s3 = boto3.client("s3")

DEST_BUCKET = "img-resized-9004"

def lambda_handler(event, context):
    record = event["Records"][0]

    source_bucket = record["s3"]["bucket"]["name"]
    key = record["s3"]["object"]["key"]

    copy_source = {
        "Bucket": source_bucket,
        "Key": key
    }

    s3.copy_object(
        Bucket=DEST_BUCKET,
        CopySource=copy_source,
        Key="resized-" + key
    )

    return {
        "statusCode": 200,
        "body": "Image processed successfully"
    }