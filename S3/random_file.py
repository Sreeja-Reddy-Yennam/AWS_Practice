import boto3

# Step 1: Connect to S3
s3 = boto3.client("s3", region_name="ap-south-1")

# Step 2: Define bucket name
BUCKET_NAME = "employee-etl-project-2026"

# Step 3: Upload file

def upload_file():

    local_file = "./input_data_in_s3.json"

    s3_key = "https://employee-etl-project-2026.s3.ap-south-1.amazonaws.com/json-file/input_data_in_s3.json"

    s3.upload_file(
        local_file,
        BUCKET_NAME,
        s3_key
    )

    print("File uploaded successfully")


upload_file()