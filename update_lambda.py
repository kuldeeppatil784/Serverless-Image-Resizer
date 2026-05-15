import boto3

lam = boto3.client("lambda")

with open("lambda.zip", "rb") as f:
    data = f.read()

lam.update_function_code(
    FunctionName="ImageResizer",
    ZipFile=data
)

print("Lambda Updated Successfully")