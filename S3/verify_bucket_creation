import boto3

s3 = boto3.client("s3", region_name="ap-south-1")

def check_bucket_exists():

    try:
        s3.head_bucket(
            Bucket="employee-etl-project-2026"
        )

        print("Bucket exists and is accessible")

        return True

    except s3.exceptions.ClientError as error:

        error_code = error.response["Error"]["Code"]

        print("Bucket check failed:", error_code)

        return False


check_bucket_exists()