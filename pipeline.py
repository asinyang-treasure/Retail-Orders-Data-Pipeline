#runnable pipeline, connect to db, create table, insert data
#sql().show --> Display table
#execute --> change/update table

import duckdb
conn = duckdb.connect('orders.duckdb')

#ingest raw data from csv
conn.execute('''CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('data/sample_orders.csv', all_varchar=true)''')
conn.sql("SELECT * FROM orders").show(max_rows=26)

#begin data cleaning

#remove whitespace, nullify empty strings, standardize case
conn.execute('''
    CREATE OR REPLACE TABLE stg_orders AS
    SELECT
        NULLIF(TRIM(order_id), '') AS order_id,
        NULLIF(TRIM(customer_id), '') AS customer_id,
        NULLIF(TRIM(customer_name), '') AS customer_name,
        LOWER(NULLIF(TRIM(customer_email), '')) AS customer_email,
        NULLIF(TRIM(product_id), '') AS product_id,
        NULLIF(TRIM(product_name), '') AS product_name,
        CASE LOWER(TRIM(product_category))
            WHEN 'electronics' THEN 'Electronics'
            WHEN 'furniture' THEN 'Furniture'
            WHEN 'office supplies' THEN 'Office Supplies'
            ELSE NULLIF(TRIM(product_category), '')
        END AS product_category,
        NULLIF(TRIM(order_amount), '') AS order_total,
        UPPER(NULLIF(TRIM(order_currency), '')) AS order_currency,
        NULLIF(TRIM(order_date), '') AS order_date,
        LOWER(NULLIF(TRIM(order_status), '')) AS order_status
    FROM orders
''')

conn.sql("SELECT * FROM stg_orders").show(max_rows=26)

#convert data type back to appropriate types
conn.execute('''CREATE OR REPLACE TABLE stg_orders_typed AS
            SELECT TRY_CAST(order_id AS INTEGER) AS order_id,
                    TRY_CAST(customer_id AS INTEGER) AS customer_id,
                    TRY_CAST(customer_name AS VARCHAR) AS customer_name,
                    TRY_CAST(customer_email AS VARCHAR) AS customer_email,
                    TRY_CAST(product_id AS INTEGER) AS product_id,
                    TRY_CAST(product_name AS VARCHAR) AS product_name,
                    TRY_CAST(product_category AS VARCHAR) AS product_category,
                    TRY_CAST(order_total AS DECIMAL(10, 2)) AS order_total,
                    TRY_CAST(order_currency AS VARCHAR) AS order_currency,
                    CAST(TRY_STRPTIME(order_date, ['%Y-%m-%d', '%m/%d/%Y']) AS DATE) AS order_date,
                    CONCAT(UPPER(LEFT(TRY_CAST(order_status AS VARCHAR), 1)), LOWER(SUBSTRING(TRY_CAST(order_status AS VARCHAR), 2, LEN(TRY_CAST(order_status AS VARCHAR))))) AS order_status
            FROM stg_orders''')
conn.sql("SELECT * FROM stg_orders_typed").show(max_rows=26)

#deduplicate records
conn.execute('''
    CREATE OR REPLACE TABLE stg_orders_dedup AS
    SELECT DISTINCT *
    FROM stg_orders_typed
''')
conn.sql("SELECT * FROM stg_orders_dedup").show(max_rows=26)

#handle null values - missing value in order_total will be flagged, others will be filled with placeholders
conn.execute('''
    CREATE OR REPLACE TABLE stg_orders_cleaned AS
    SELECT order_id,
           COALESCE(customer_id, -1) AS customer_id,
           COALESCE(customer_name, 'No Customer Name') AS customer_name,
           COALESCE(customer_email, 'No Customer Email') AS customer_email,
            product_id,
            product_name,
            product_category,
            order_total,
            order_currency,
            order_date,
            order_status,
            order_total IS NULL AS missing_order_total
           FROM stg_orders_dedup
           ''')
conn.sql("SELECT * FROM stg_orders_cleaned").show(max_rows=26)

conn.close()