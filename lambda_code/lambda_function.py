import json
import random
import uuid
from datetime import datetime, timezone

import boto3

s3 = boto3.client("s3")

BUCKET_NAME = "de-multi-tenant-etl-san"


def generate_record():
    countries = {
        "India": ["Mumbai", "Bangalore", "Delhi", "Hyderabad"],
        "USA": ["New York", "Chicago", "Seattle", "Austin"],
        "UK": ["London", "Manchester", "Liverpool"],
    }

    country = random.choice(list(countries.keys()))
    city = random.choice(countries[country])

    customer_id = f"CUST{random.randint(100, 999)}"

    return {
        "record_id": f"REC{uuid.uuid4().hex[:8].upper()}",
        "customer_id": customer_id,
        "customer_name": f"Customer {random.randint(1, 1000)}",
        "email": f"{customer_id.lower()}@email.com",
        "country": country,
        "city": city,
        "order_amount": round(random.uniform(100, 5000), 2),
        "currency": "INR" if country == "India" else "USD",
        "order_status": random.choice(["Completed", "Pending", "Cancelled"]),
        "order_timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


def lambda_handler(event, context):
    client_id = "CLIENT001"
    current_time = datetime.now(timezone.utc)

    payload = {
        "client_id": client_id,
        "records": [generate_record() for _ in range(10)],
    }

    s3_key = (
        f"raw/"
        f"client_id={client_id}/"
        f"year={current_time:%Y}/"
        f"month={current_time:%m}/"
        f"day={current_time:%d}/"
        f"dataset_{current_time:%Y%m%d_%H%M%S}.json"
    )

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=s3_key,
        Body=json.dumps(payload, indent=2),
        ContentType="application/json",
    )

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "message": "Dataset uploaded successfully.",
                "bucket": BUCKET_NAME,
                "key": s3_key,
            }
        ),
    }