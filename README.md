# Multi-Tenant ETL Platform

## Project Overview

The **Multi-Tenant ETL Platform** is an end-to-end AWS Data Engineering project that simulates data ingestion from multiple clients using AWS Lambda, processes the data using AWS Glue (PySpark), stores it in a partitioned data lake on Amazon S3, catalogs it with AWS Glue Crawler, orchestrates the workflow using Apache Airflow running locally in Docker, and enables analytics using Amazon Athena.

The project demonstrates a production-style serverless ETL architecture while keeping the implementation simple enough for learning and portfolio purposes.

---

# Architecture

```
                    Apache Airflow (Docker)
                              │
                              ▼
                  AWS Lambda (Data Generator)
                              │
                              ▼
                     Amazon S3 Raw Layer
                              │
                              ▼
                     AWS Glue ETL (PySpark)
                              │
                              ▼
                Amazon S3 Processed (Parquet)
                              │
                              ▼
                      AWS Glue Crawler
                              │
                              ▼
                  AWS Glue Data Catalog
                              │
                              ▼
                        Amazon Athena
```

---

# Tech Stack

- Python
- SQL
- PySpark
- Apache Airflow (Docker)
- Docker & Docker Compose
- AWS CLI
- AWS Lambda
- Amazon S3
- AWS Glue ETL
- AWS Glue Crawler
- AWS Glue Data Catalog
- Amazon Athena
- IAM
- Amazon CloudWatch

---

# Project Structure

```
multi-tenant-etl-platform/

│
├── airflow/
│   ├── dags/
│   │   └── multi_tenant_etl_pipeline.py
│   ├── plugins/
│   ├── logs/
│   ├── docker-compose.yaml
│   ├── requirements.txt
│   └── .env
│
├── lambda_code/
│   └── lambda_function.py
│
├── glue/
│   └── multi_tenant_etl.py
│
├── sql/
│   ├── analytics_queries.sql
│   └── validation_queries.sql
│
├── screenshots/
│
├── requirements.txt
│
└── README.md
```

---

# AWS Resources

## S3 Bucket

```
de-multi-tenant-etl-san
```

### Bucket Structure

```
de-multi-tenant-etl-san/

│
├── raw/
│
├── processed/
│
├── athena-results/
│
└── logs/
```

---

## Lambda Function

```
multi-tenant-data-generator
```

---

## Glue Job

```
multi-tenant-etl
```

---

## Glue Crawler

```
multi-tenant-crawler
```

---

## Glue Database

```
multi_tenant_db
```

---

## Athena Table

```
client_data
```

---

# Data Flow

```
Airflow
    │
    ▼
Lambda
    │
    ▼
S3 Raw
    │
    ▼
Glue ETL
    │
    ▼
S3 Processed
    │
    ▼
Glue Crawler
    │
    ▼
Glue Catalog
    │
    ▼
Athena
```

---

# Raw Layer

Each Lambda execution uploads one JSON file into the raw layer.

Example structure:

```
raw/
└── client_id=CLIENT001/
    └── year=2026/
        └── month=07/
            └── day=07/
                └── dataset_20260707_102303.json
```

Example JSON

```json
{
  "client_id": "CLIENT001",
  "records": [
    {
      "record_id": "REC123456",
      "customer_id": "CUST101",
      "customer_name": "John Smith",
      "email": "john@email.com",
      "country": "India",
      "city": "Bangalore",
      "order_amount": 1200.5,
      "currency": "INR",
      "order_status": "Completed",
      "order_timestamp": "2026-07-07T10:23:03Z"
    }
  ]
}
```

---

# Processed Layer

The Glue ETL job performs:

- Schema validation
- Flatten nested JSON
- Mandatory field validation
- Duplicate removal
- Timestamp conversion
- Add ingestion timestamp
- Convert JSON to Parquet
- Partition the output

Output structure

```
processed/
└── client_id=CLIENT001/
    └── year=2026/
        └── month=07/
            └── day=07/
                └── part-00000.parquet
```

---

# Airflow Workflow

```
Start
   │
   ▼
Invoke Lambda
   │
   ▼
Run Glue ETL
   │
   ▼
Run Glue Crawler
   │
   ▼
End
```

---

# Glue ETL Responsibilities

- Read JSON from S3 Raw
- Explode records array
- Validate mandatory fields
- Remove duplicate records
- Convert timestamp datatype
- Add ingestion timestamp
- Write partitioned Parquet to S3

---

# Apache Airflow

The project uses **Apache Airflow running locally in Docker**.

Airflow orchestrates:

1. Invoke Lambda
2. Run Glue Job
3. Run Glue Crawler

---

# AWS Credentials

Airflow uses locally mounted AWS credentials.

```
~/.aws/credentials

~/.aws/config
```

These credentials are mounted into the Docker containers.

---

# IAM Permissions

The IAM user requires access to:

- Amazon S3
- AWS Lambda
- AWS Glue
- AWS Glue Crawler
- AWS Glue Data Catalog
- Amazon Athena
- CloudWatch Logs

---

# Running the Project

## 1. Start Airflow

```bash
docker compose up -d
```

---

## 2. Open Airflow

```
http://localhost:8080
```

---

## 3. Trigger DAG

Run

```
multi_tenant_etl_pipeline
```

---

## Workflow Execution

```
Lambda
↓

JSON uploaded to S3

↓

Glue ETL

↓

Parquet written to S3

↓

Glue Crawler

↓

Glue Catalog Updated

↓

Athena Ready
```

---

# Athena Example Queries

## Total Records

```sql
SELECT COUNT(*)
FROM client_data;
```

---

## Records by Country

```sql
SELECT
country,
COUNT(*) AS total_orders
FROM client_data
GROUP BY country
ORDER BY total_orders DESC;
```

---

## Total Sales by Country

```sql
SELECT
country,
SUM(order_amount) AS total_sales
FROM client_data
GROUP BY country
ORDER BY total_sales DESC;
```

---

## Orders by Status

```sql
SELECT
order_status,
COUNT(*) AS total_orders
FROM client_data
GROUP BY order_status;
```

---

# Features

- Multi-tenant data ingestion
- Serverless architecture
- Automated ETL pipeline
- Partitioned data lake
- PySpark transformations
- Schema validation
- Duplicate removal
- Apache Airflow orchestration
- AWS Glue Catalog integration
- Athena analytics

---

# Learning Outcomes

This project demonstrates:

- Building an end-to-end ETL pipeline
- Working with AWS Glue and PySpark
- Using Apache Airflow for orchestration
- Designing partitioned data lakes on Amazon S3
- Managing AWS IAM permissions
- Querying data using Amazon Athena
- Implementing production-style AWS Data Engineering workflows

---

# Author

**Dhananjay Kharkar**

Data Engineering Portfolio Project