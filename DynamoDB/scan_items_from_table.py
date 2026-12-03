import boto3
from boto3.dynamodb.conditions import Attr

dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")

table = dynamodb.Table("DataAssets_2")

response = table.scan(
    FilterExpression=Attr("status").eq("FAILED")
)

failed_records = response["Items"]

if len(failed_records) == 0:
    print("PASS: No failed records found")
else:
    print("FAIL: Failed records found")

    for item in failed_records:
        print(item)