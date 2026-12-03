import boto3
from botocore.exceptions import ClientError

# Step 1: Connect to DynamoDB
dynamodb = boto3.resource(
    "dynamodb",
    region_name="ap-south-1"
)

# Step 2: Select table
table = dynamodb.Table("DataAssets_2")

response = table.get_item(
    Key={
        "requestId": "REQ1001",
        "assetId": "A101"
    }
)

item = response.get("Item")

if item:
    print("Record found:", item)
else:
    print("Record not found")