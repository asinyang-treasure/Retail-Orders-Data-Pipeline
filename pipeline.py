#runnable pipeline, connect to db, create table, insert data
#sql().show --> Display table
#execute --> change/update table

import duckdb
conn = duckdb.connect('orders.duckdb')

#ingest raw data from csv
raw_table = conn.execute('''CREATE TABLE IF NOT EXISTS orders AS SELECT * FROM read_csv_auto('data/sample_orders.csv')''')
raw_table.sql("SELECT * FROM orders").show(max_rows=26)

conn.close()