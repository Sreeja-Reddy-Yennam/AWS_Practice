import boto3

try:
    dynamodb = boto3.resource(
        "dynamodb",
        region_name="ap-south-1"
    )

    table = dynamodb.Table("DataAssets_2")

    print("DynamoDB connection successful!")
    print("Table status:", table.table_status)

except Exception as e:
    print("Error:", e)