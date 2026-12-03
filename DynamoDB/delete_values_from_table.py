import boto3
from botocore.exceptions import ClientError

# Step 1: Connect to DynamoDB
dynamodb = boto3.resource(
    "dynamodb",0
    region_name="ap-south-1"
)

# Step 2: Select table
table = dynamodb.Table("DataAssets_2")

response = table.delete_item(
    Key={
        "requestId": "REQ1001",
        "assetId": "A101"
    },
    ReturnValues="ALL_OLD"
)

print("Record deleted successfully!")
print("Deleted record:", response.get("Attributes"))