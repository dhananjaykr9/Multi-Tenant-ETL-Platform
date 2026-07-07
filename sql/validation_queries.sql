-- ============================================================
-- Validation Queries
-- ============================================================

-- Total records
SELECT COUNT(*) AS total_records
FROM client_data;

-- Check for duplicate record IDs
SELECT
    record_id,
    COUNT(*) AS duplicate_count
FROM client_data
GROUP BY record_id
HAVING COUNT(*) > 1;

-- Check for NULL mandatory fields
SELECT *
FROM client_data
WHERE
    record_id IS NULL
    OR customer_id IS NULL
    OR customer_name IS NULL
    OR email IS NULL
    OR country IS NULL
    OR city IS NULL
    OR order_amount IS NULL
    OR currency IS NULL
    OR order_status IS NULL
    OR order_timestamp IS NULL;

-- Validate partition distribution
SELECT
    client_id,
    year,
    month,
    day,
    COUNT(*) AS records
FROM client_data
GROUP BY
    client_id,
    year,
    month,
    day
ORDER BY
    year,
    month,
    day;

-- Check data types and timestamp values
SELECT
    record_id,
    order_timestamp,
    ingestion_timestamp
FROM client_data
LIMIT 20;

-- Verify unique customers
SELECT
    COUNT(DISTINCT customer_id) AS unique_customers
FROM client_data;

-- Verify client IDs
SELECT DISTINCT client_id
FROM client_data;