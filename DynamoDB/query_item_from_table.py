import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")

table = dynamodb.Table("DataAssets_2")

response = table.query(
    KeyConditionExpression=Key("requestId").eq("REQ1001")
)

items = response["Items"]

for item in items:
    print(item)