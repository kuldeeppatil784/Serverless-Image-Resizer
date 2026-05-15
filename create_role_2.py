import boto3, json

iam = boto3.client("iam")

trust = {
 "Version":"2012-10-17",
 "Statement":[{
   "Effect":"Allow",
   "Principal":{"Service":"lambda.amazonaws.com"},
   "Action":"sts:AssumeRole"
 }]
}

role = iam.create_role(
    RoleName="ImageResizeRole",
    AssumeRolePolicyDocument=json.dumps(trust)
)

iam.attach_role_policy(
    RoleName="ImageResizeRole",
    PolicyArn="arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
)

iam.attach_role_policy(
    RoleName="ImageResizeRole",
    PolicyArn="arn:aws:iam::aws:policy/AmazonS3FullAccess"
)

print(role["Role"]["Arn"])