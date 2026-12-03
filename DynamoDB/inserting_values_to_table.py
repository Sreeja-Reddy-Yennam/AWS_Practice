
import boto3

db = boto3.resource(
    "dynamodb",
    region_name="ap-south-1"
)

# below is for insert data into tables
table = db.Table("DataAssets_2")

records = [
    ("REQ1001", "A101", "SUCCESS", "Customer"),
    ("REQ1001", "A102", "SUCCESS", "Product"),
    ("REQ1001", "A103", "FAILED", "Orders"),
    ("REQ1001", "A104", "PROCESSING", "Shipment"),
    ("REQ1001", "A105", "SUCCESS", "Carrier"),

    ("REQ1002", "A201", "SUCCESS", "Customer"),
    ("REQ1002", "A202", "FAILED", "Invoice"),
    ("REQ1002", "A203", "SUCCESS", "Payment"),
    ("REQ1002", "A204", "PROCESSING", "Delivery"),

    ("REQ1003", "A301", "FAILED", "Inventory"),
    ("REQ1003", "A302", "SUCCESS", "Supplier"),
    ("REQ1003", "A303", "SUCCESS", "Location"),
    ("REQ1003", "A304", "FAILED", "Transport"),

    ("REQ1004", "A401", "SUCCESS", "Warehouse"),
    ("REQ1004", "A402", "PROCESSING", "Tracking")
]

with table.batch_writer() as batch:

    for request_id, asset_id, status, name in records:

        batch.put_item(
            Item={
                "requestId": request_id,
                "assetId": asset_id,
                "status": status,
                "assetName": name,
                "sourceSystem": "INGESTION",
                "createdDate": "2026-12-01",
                "updatedDate": "2026-12-02",
                "recordCount": 100,
                "expiryTime": 1893456000
            }
        )

print("15 records inserted successfully!")
