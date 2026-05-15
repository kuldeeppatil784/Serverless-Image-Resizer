import boto3

s3 = boto3.client("s3")
lam = boto3.client("lambda")

bucket = "img-source-9004"

func_arn = "arn:aws:lambda:ap-south-1:475432297908:function:ImageResizer"

lam.add_permission(
    FunctionName="ImageResizer",
    StatementId="s3invoke",
    Action="lambda:InvokeFunction",
    Principal="s3.amazonaws.com",
    SourceArn=f"arn:aws:s3:::{bucket}"
)

s3.put_bucket_notification_configuration(
    Bucket=bucket,
    NotificationConfiguration={
        "LambdaFunctionConfigurations":[
            {
                "LambdaFunctionArn": func_arn,
                "Events":["s3:ObjectCreated:*"]
            }
        ]
    }
)

print("Trigger Connected")