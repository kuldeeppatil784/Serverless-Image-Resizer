import boto3

lam = boto3.client("lambda")

with open("lambda.zip", "rb") as f:
    data = f.read()

response = lam.create_function(
    FunctionName="ImageResizer",
    Runtime="python3.12",
    Role="arn:aws:iam::475432297908:role/ImageResizeRole",
    Handler="lambda_function.lambda_handler",
    Code={"ZipFile": data},
    Timeout=60,
    MemorySize=256
)

print(response["FunctionArn"])