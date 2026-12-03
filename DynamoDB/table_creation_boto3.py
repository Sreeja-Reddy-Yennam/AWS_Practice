import  boto3
from botocore.exceptions import ClientError

# Step 1: Connect to DynamoDB ("We use Boto3's resource method to establish a high-level interface with Amazon DynamoDB.
#  We specify the service name as DynamoDB and the AWS region as ap-south-1, which is Mumbai. 
# The returned resource object is stored in a variable, which we use to access DynamoDB tables and perform database operations.")
dynamodb_table = boto3.resource("dynamodb", region_name = "ap-south-1")

# Step 2: Define table name
table_name = "DataAssets_2"

try:
    # Step 3: Create DynamoDB table
    table = dynamodb_table.create_table(
        TableName=table_name,

        # Step 4: Define primary key
        KeySchema=[
            {
                "AttributeName": "requestId",
                "KeyType": "HASH"  # Partition key
            },
            {
                "AttributeName": "assetId",
                "KeyType": "RANGE"  # Sort key
            }
        ],

        # Step 5: Define attribute types
        AttributeDefinitions=[
            {
                "AttributeName": "requestId",
                "AttributeType": "S"
            },
            {
                "AttributeName": "assetId",
                "AttributeType": "S"
            }
        ],

        # Step 6: Billing mode
        BillingMode="PAY_PER_REQUEST"
    )

    # Step 7: Wait until table becomes active
    table.wait_until_exists()

    print("Table created successfully!")
    print("Table name:", table.table_name)
    print("Table status:", table.table_status)

except ClientError as e:

    if e.response["Error"]["Code"] == "ResourceInUseException":
        print("Table already exists!")

    else:
        print("Error creating table:", e)



#below line is to understand
print("im learning AWS dynamo db with boto3")
